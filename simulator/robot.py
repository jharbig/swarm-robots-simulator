from simulator.robotmodel import Robotmodel
import utility as util
import numpy as np


class Robot:
    """
    The class DefaultRobot fungates as parentclass for each Robot. Every Robot should inherit from this class to ensure compatibility.
    The look_compute method has to be overwritten by each individual robot. Example Robots inheriting from this class are StupidRobot, RandomRobot and GoToAvgPosRobot.
    """

    name = "Robot"
    debug_levels = ["Viewing Range Circle", "Smallest Enclosing Circle", "Target Point (Line)", "Target Point (Point)"]

    ###################################################################################
    # ------------------- init and property attributes block begins -------------------#
    ###################################################################################

    def __init__(self, id=None, position=(None, None), rm=None, swarm=None, light=None):
        # TODO use the @property decorator for these variables aswell
        if rm is None:
            self.rm = self.get_default_robot_model()
        else:
            self.rm = rm
        self.position = np.array(position)
        self.next_position = None
        self.id = id
        self.swarm = swarm  # TODO property
        if self.rm.luminous:
            self.light = light
            self.next_light = None

    @property
    def id(self):
        return self._id

    @id.setter
    def id(self, id_n):
        self._id = id_n

    @property
    def position(self):
        return self._position

    @position.setter
    def position(self, pos):
        pos = np.array(pos)
        if pos is None:
            raise TypeError("Position cannot be None.")
        if len(pos) != self.rm.dimensions:
            raise ValueError("Position is in wrong dimension.")
        if self.rm.grid:
            for i in pos:
                if int(i) != i:
                    raise ValueError(
                        "On the grid each robot can only move onto coordinates of type integer."
                    )

        # update spacial data structure for optimization
        try:
            if self.swarm.optimize and len(pos) == 2:
                self.swarm.update_sp_matrix(self, next_pos=pos)
        except AttributeError:
            pass

        # set position
        self._position = pos

    @property
    def rm(self):
        return self._rm

    @rm.setter
    def rm(self, model):
        if type(model) != Robotmodel:
            raise TypeError("Please enter an object of type 'Robotmodel'.")
        if model.robot_model_is_used_only_for_update:
            self._rm = self.get_default_robot_model()
            self._rm.__update__(model)
        else:
            self._rm = model

    ###################################################################################
    # ------------------- init and property attributes block ends ---------------------#
    ###################################################################################

    def look_compute(self):
        """
        Computes the next position/ move of the robot. This method has to be overwritten by the inheriting Robot implementation.
        :return: next position
        """
        return None

    def move(self):
        """
        Executes a move on the robot according to the LCM Cycles. Returns True if position or light has changed
        :return: Boolean, True if any state has changed
        """
        if self.rm.dynamic:
            state_changed = False

            # Handle position update if next position is defined
            if self.next_position is not None:
                movement_vector = self.next_position - self.position
                distance_to_next = np.linalg.norm(movement_vector)

                if distance_to_next > self.rm.step_size:
                    direction_normalized = movement_vector / distance_to_next
                    self.position += direction_normalized * self.rm.step_size
                    state_changed = True  # Movement is ongoing, state has changed
                else:
                    self.position = self.next_position
                    self.next_position = None  # Reset next_position after reaching it
                    state_changed = True  # Target reached, state has changed

            # Handle light update if robot is luminous and a new light state is defined
            if self.rm.luminous and self.next_light is not None:
                if self.light != self.next_light:
                    self.light = self.next_light
                    state_changed = True  # Light state has changed
                self.next_light = None  # Reset next_light after updating

            return state_changed
        else:
            if self.next_position is not None:
                if not all(self.position - self.next_position == 0):
                    self.position = self.next_position
                    self.next_position = None
                    return True
            if self.rm.luminous and self.next_light is not None:
                self.light = self.next_light
                self.next_light = None
                return True
            return False

    def distance(self, r):
        """
        Measures the distance to another robot.
        :param r: the robot we want to measure the distance to
        :return: the computed distance
        """
        return np.linalg.norm(self.position - r.position)

    def get_debug_labels(self):
        return None

    def debug_plot_list(self):
        return None

    def distance_to_point(self, point):
        """
        Measures the distance to a specific point.
        :param point: the point we want to measure the distance to
        :return: the computed distance
        """
        return np.linalg.norm(self.position - point)

    def all_limit_circles(self, target):
        """
        Computes the limit circle for this robot to all connected robots and outputs the furthest point this robot can move into the the direction of the given point.
        :param target: the position this robot wants to go to.
        :return: furthest point this robot can move.
        """
        connected_neighbors = self.compute_neighborhood(
            viewing_range=self.rm.limit_circle_size
        )  # compute all robots we do not want to lose connection to

        min_point = [target, self.distance_to_point(target)]
        for rb in connected_neighbors:
            pos = self.limit_circle(rb, target)
            distance = self.distance_to_point(pos)
            if distance < min_point[1]:
                min_point = [pos, distance]
        return min_point[0]

    def limit_circle(self, r, target):
        """
        For documentation about the used formula see https://ieeexplore.ieee.org/document/795787
        """
        if r.distance_to_point(target) <= self.rm.limit_circle_size / 2:
            return target
        d = self.distance(r)
        d2 = self.distance_to_point(target)
        if d2 == 0:  # avoid division by zero
            return target
        theta = np.arctan2(
            target[1] - self.position[1], target[0] - self.position[0]
        ) - np.arctan2(
            r.position[1] - self.position[1], r.position[0] - self.position[0]
        )
        l = (d / 2) * np.cos(theta) + np.sqrt(
            (self.rm.limit_circle_size / 2) ** 2 - ((d / 2) * np.sin(theta)) ** 2
        )

        pos = self.position + l / d2 * (
                target - self.position
        )  # l/d2 is the change factor and t-self.p is the change vector
        return pos

    def compute_neighborhood(self, viewing_range=None):
        """
        Computes the neighbored robots of this robot based on the viewing range given from the Robotmodel.
        :return: list of neighbored robots
        """
        return self.swarm.compute_neighborhood(self, viewing_range=viewing_range)

    def get_debug_plot(self, level):
        """
        returns additional infos which can be displayed
        :param level:
        :return: [list-x-coord, list-y-coord, str, list-x-coord, list-y-coord, str, ...]
        """
        if level == 0:
            return []
        if level == 1:
            if not self.rm.luminous:
                n_pos = self.look_compute()
            else:
                n_pos, _ = self.look_compute()
            if n_pos is None:
                n_pos = self.position
            return self.get_plot_coordinates(self.position, n_pos) + ["-r"]
        return []

    def get_plot_color(self):
        """
        Returns the color char for matplotlib (e.g. 'r' for red, 'b' for blue, 'y' for yellow, 'g' for green,
        '' for default)
        :return:
        """
        if not self.rm.luminous:
            return ""
        if type(self.light) is str and len(self.light) == 1:
            return self.light
        return ""

    @staticmethod
    def get_plot_coordinates(*coordinates):
        x = []
        y = []
        for coord in coordinates:
            x.append(coord[0])
            y.append(coord[1])
        return [x, y]

    @staticmethod
    def get_circle_plot(radius, center):
        center = np.array(center)
        phis = np.arange(0, 6.28, 0.01)
        return [radius * np.cos(phis) + center[0], radius * np.sin(phis) + center[1]]

    def __str__(self):
        return "ID: " + str(self.id) + ", Position: " + str(self.position)

    @staticmethod
    def get_default_robot_model():
        """
        Returns the default robot model for the algorithm
        :return:
        """
        return Robotmodel.get_default_robot_model()

    @staticmethod
    def check_execution_finished(
            previous_positions, current_positions, previous_lights=None, current_lights=None
    ):
        return util.AbortCondition.abort_when_no_position_changed(
            previous_positions, current_positions
        )

    @staticmethod
    def get_algorithm_specific_global_plot(swarm):
        return []
