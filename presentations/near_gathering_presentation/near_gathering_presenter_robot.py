import numpy as np

from simulator import Robot, Robotmodel
import presentations.near_gathering_presentation.near_ganthering_helper_copy as near_gathering
import utility as util
from algorithms import CircleFormationRobot, GoToCenterRobot


class NearGatheringPresenterRobot(Robot):
    name = "Near Gathering Go-To-Center"
    @staticmethod
    def get_default_robot_model():
        rm = Robot.get_default_robot_model()
        rm.__update__(Robotmodel(viewing_range=3, limit_circle_size=1))
        return rm

    @staticmethod
    def check_execution_finished(
        previous_positions, current_positions, previous_lights=None, current_lights=None
    ):
        return util.AbortCondition.abort_when_swarm_in_square_of_size_tau(current_positions, 0.5)

    def __init__(self, id=None, position=(None, None), rm=Robotmodel(), swarm=None, light=None):
        super().__init__(id, position, rm, swarm, light)
        self.epsilon = 0.49
        self.tau = self.rm.viewing_range * 2/3
        self.one = False

    def look_compute(self):
        target = self.calculate_target_point()

        coll_points = self.get_collision_points(target)

        coll_free_point = self.calculate_collision_free_point(coll_points, target)

        return coll_free_point

    def calculate_target_point(self):
        target = near_gathering.calculate_target_point(viewing_range=self.rm.viewing_range, robot=self, tau=self.tau)
        return target

    def get_collision_points(self, target):
        neighborhood_tau = self.compute_neighborhood(self.tau)
        coll_vec = [self.position, target]
        coll_points = near_gathering.calculate_collision_points(neighborhood=neighborhood_tau,
                                                                viewing_range=self.rm.viewing_range, tau=self.tau,
                                                                collvec_i=coll_vec)
        return coll_points

    def calculate_collision_free_point(self, coll_points, target):
        d_min = 0
        for i in coll_points:
            if i[0] != target[0] and i[1] != target[1]:
                if d_min == 0:
                    d_min = near_gathering.get_distance(i, target)
                else:
                    d_min = min(near_gathering.get_distance(i, target), d_min)
        distance_to_target = d_min * self.epsilon * (2 / self.tau) * (
            near_gathering.get_distance(target, self.position))
        coll_free_point = near_gathering.get_point_on_vector(target, self.position, distance_to_target)
        return coll_free_point

    def get_debug_plot(self, level):
        """
        returns additional infos which can be displayed
        :param level:
        :return: [list-x-coord, list-y-coord, str, list-x-coord, list-y-coord, str, ...]
        """
        if level == 1:
            return super(NearGatheringPresenterRobot, self).get_debug_plot(level)

        target = self.calculate_target_point()

        target_point_plot = self.get_plot_coordinates(self.position, target) + ["-r"]
        if level == "target":
            return target_point_plot

        tau_circle_plot = self.get_circle_plot(radius=self.tau, center=self.position) + ["-g"]
        if level == "tau":
            return tau_circle_plot

        coll_points = self.get_collision_points(target)
        #print(self.id, self.position, target, coll_points)
        coll_plot = self.get_plot_coordinates(*coll_points) + ["xk"]
        if level == 4:
            return target_point_plot + coll_plot

        coll_free_point = self.calculate_collision_free_point(coll_points, target)
        coll_free_plot = self.get_plot_coordinates(coll_free_point) + ["or"]
        if level == "target+coll-free":
            return target_point_plot + coll_free_plot

        if level == 6:
            return target_point_plot + coll_free_plot + coll_plot

        viewing_range_plot = self.get_circle_plot(self.rm.viewing_range, self.position) + ["-r"]
        if level == "viewing-range":
            return viewing_range_plot

        conn_range_plot = self.get_circle_plot(self.rm.limit_circle_size, self.position) + ["-g"]
        if level == "connectivity-range":
            return conn_range_plot

        if level == "ranges":
            return conn_range_plot + viewing_range_plot

        small_tau = 0.2
        if level == "small-target":
            small_target = near_gathering.get_point_on_vector(self.position, target, small_tau)
            small_target_point_plot = self.get_plot_coordinates(self.position, small_target) + ["-r"]
            if near_gathering.get_distance(target, self.position) < small_tau:
                return target_point_plot
            return small_target_point_plot

        if level == "viewing-range-and-all-targets":
            all_target_plots = []
            for r in self.swarm.robots:
                all_target_plots += r.get_debug_plot("target")
            return all_target_plots + conn_range_plot

        if level == "ranges-and-all-targets":
            all_target_plots = []
            for r in self.swarm.robots:
                all_target_plots += r.get_debug_plot("target")
            return all_target_plots + conn_range_plot + viewing_range_plot

        viewing_range_puss_small_tau_plot = self.get_circle_plot(self.rm.limit_circle_size + 2*small_tau, self.position) + ["-r"]
        small_tau_plot = self.get_circle_plot(2*small_tau, self.position) + ["-k"]
        if level == "ranges-and-all-small-targets":
            all_target_plots = []
            for r in self.swarm.robots:
                all_target_plots += r.get_debug_plot("small-target")
            return all_target_plots + conn_range_plot + viewing_range_puss_small_tau_plot

        if level == "ranges-and-tau-and-all-small-targets":
            all_target_plots = []
            for r in self.swarm.robots:
                all_target_plots += r.get_debug_plot("small-target")
            return all_target_plots + conn_range_plot + viewing_range_puss_small_tau_plot + small_tau_plot

        if level == "connectivity-graph":
            conn_graph_plot = []
            for r in self.compute_neighborhood(self.rm.limit_circle_size):
                line_to_robot_plot = self.get_plot_coordinates(self.position, r.position) + ["-y"]
                conn_graph_plot += line_to_robot_plot
            return conn_graph_plot

        if level == "fake-global-SEC":
            midpoint = np.array((1.6373951569264067, 1.4786255411255413)) + (0,5.99)
            fake_sec = self.get_circle_plot(6, midpoint) + ["-k"]
            return fake_sec

        if level == "fake-global-SEC-and-connectivity-graph":
            conn_graph_plot = self.get_debug_plot("connectivity-graph")
            fake_sec = self.get_debug_plot("fake-global-SEC")
            return fake_sec + conn_graph_plot

        if level == "fake-global-SEC-and-target":
            midpoint = np.array((1.6373951569264067, 1.4786255411255413)) + (0,5.99)
            fake_sec = self.get_circle_plot(6, midpoint) + ["-k"]
            return fake_sec + super(NearGatheringPresenterRobot, self).get_debug_plot(1)
        return []


class NearGatheringGoToDiameterRobot(NearGatheringPresenterRobot):
    name = "Near Gathering with Go-To-Large-Diameter"
    # the purpose is a more interesting movement pattern for avoiding collisions, because in go to center hardly collisions happen
    def calculate_target_point(self):
        vr_robots = self.compute_neighborhood(viewing_range=self.rm.viewing_range)
        # sort robots in viewing range to compute deterministic pseudorandom target robot
        vr_robots = util.sort_robots_by_id(vr_robots)
        # find own index in list
        self_index = 0
        for i, r in enumerate(vr_robots):
            if r == self:
                self_index = i
        # find the first robot in distance larger tau/2 + 0.1 (order is determinsitic)
        target_robot = None
        for r in vr_robots[self.id+1:]:
            if self.distance(r) >= self.tau/2 + 0.1:
                target_robot = r
        if target_robot is not None:
            for r in vr_robots[0:self.id]:
                if self.distance(r) >= self.tau / 2 + 0.1:
                    target_robot = r

        # if no target robot found: normal GoToCenter
        if target_robot is None:
            return super(NearGatheringGoToDiameterRobot, self).calculate_target_point()

        # target point is tau/2 toward this pseudorandom target robot
        res = near_gathering.get_point_on_vector(self.position, target_robot.position, self.tau/2)
        return res


class NearGatheringAndCircleFormation(NearGatheringPresenterRobot, CircleFormationRobot):
    @staticmethod
    def check_execution_finished(
        previous_positions, current_positions, previous_lights=None, current_lights=None
    ):
        return False

    def look_compute(self):
        if "near-gathered" in self.swarm.global_algorithm_information:
            return CircleFormationRobot.look_compute(self)
        elif self.id == 0 \
            and util.AbortCondition.abort_when_swarm_in_square_of_size_tau(util.robot_positions(self.swarm.robots), 1):
            self.swarm.global_algorithm_information["near-gathered"] = True
        return super(NearGatheringAndCircleFormation, self).look_compute()


class NearGatheringDontMove(NearGatheringPresenterRobot):
    def look_compute(self):
        return self.position

class NearGatheringGoToCenterNoAddVR(NearGatheringPresenterRobot, GoToCenterRobot):
    def calculate_target_point(self):
        tmp_vr = self.rm.viewing_range
        self.rm.viewing_range = 1
        target = GoToCenterRobot.look_compute(self)
        self.rm.viewing_range = tmp_vr
        return target


