from simulator.robot import Robot
from simulator.robotmodel import Robotmodel
import numpy as np
import utility as util

import threading
from threading import Thread
from multiprocessing import Process
import time


class Swarm:
    """
    The class Swarm is responsible for the Robot objects. It creates instances of robots as given by the "robot_coordinates" parameter.
    It also includes default values for the simulated robot and the robotmodel, which should both be overwritten for a meaningful usage.
    """

    robots = None
    timestep = None

    ###################################################################################
    # ------------------- init and property attributes block begins -------------------#
    ###################################################################################
    def __init__(
            self,
            robot_coordinates=None,
            RobotClass=Robot,
            rm=None,
            robot_lights=None,
            optimize=True,
            abort_when_execution_finished=True,
            max_iterations=None,
            parallelize=False,
    ):
        # initialize all robots
        # TODO detect if coordinates have correct format
        if not issubclass(RobotClass, Robot):
            raise TypeError(
                "The entered robot class has to inherit from 'DefaultRobot'."
            )
        self.RobotClass = RobotClass

        self._parallelize = parallelize

        # assert isinstance(Robot.DEFAULT_RM, Robotmodel)
        self.rm = RobotClass.get_default_robot_model()
        # assert isinstance(self.rm, Robotmodel)
        if rm is not None:
            self.rm.__update__(rm)

        self.next_robot_id = 0
        self.robots = []

        if robot_coordinates is None:
            robot_coordinates = []
        if not self.rm.luminous:
            for coordinate in robot_coordinates:
                self.add_robot(coordinate=coordinate)
        else:
            if robot_lights is None:
                robot_lights = [self.rm.initial_light for _ in robot_coordinates]
            elif len(robot_lights) != len(robot_coordinates):
                raise ValueError(
                    "Number of lights must match number of coordinates, if given."
                )
            for coordinate, light in zip(robot_coordinates, robot_lights):
                self.add_robot(coordinate=coordinate, light=light)

        self.timestep = 0

        self.optimize = optimize
        self.final_state = False
        self.final_timestep = None

        self.min_point, self.max_point = self.global_min_max_coor()
        self.operation_room = np.absolute(self.max_point - self.min_point).astype(int)
        if self.rm.dimensions == 2:
            # spatial matrix is only implemented for 2D optimization
            self.sp_matrix = (
                self.init_sp_matrix()
            )  # spatial datastructure in form of a 2D matrix
        if self.optimize:
            self.shared_information_for_robots = (
                dict()
            )  # if multiple robots compute the same, this can be shared here
        self.global_algorithm_information = dict()
        self.abort_when_execution_finished = abort_when_execution_finished
        if max_iterations is None:
            self.max_iterations = np.inf
        else:
            self.max_iterations = max_iterations

    @property
    def rm(self):
        return self._rm

    @rm.setter
    def rm(self, model):
        if type(model) != Robotmodel:
            raise TypeError("Please enter an object of type 'Robotmodel'.")
        if model.robot_model_is_used_only_for_update:
            raise AttributeError("Robot model must not be used for override")
        self._rm = model

    def recalibrate_sp_matrix(self):
        self.sp_matrix = self.init_sp_matrix()

    def init_sp_matrix(self):
        # only support 2D case
        # TODO do not execute this in any other dimension
        self.min_point, self.max_point = self.global_min_max_coor()
        self.operation_room = np.absolute(self.max_point - self.min_point).astype(int)

        matrix = [
            [[] for _ in range(self.operation_room[1] + 1)]
            for _ in range(self.operation_room[0] + 1)
        ]
        for r in self.robots:
            xy = r.position - self.min_point
            matrix[int(xy[0])][int(xy[1])].append(r)
        return matrix

    def global_min_max_coor(self):
        positions = util.robot_positions(self.robots)
        return util.positions_min_max_coordinate(positions=positions, dimensions=self.rm.dimensions)

    ###################################################################################
    # ------------------- init and property attributes block ends ---------------------#
    ###################################################################################

    def add_robot(self, coordinate, light=None):
        if not self.rm.luminous:
            robot = self.RobotClass(self.next_robot_id, coordinate, self.rm, self)
            self.robots.append(robot)
        else:
            robot = self.RobotClass(
                self.next_robot_id, coordinate, self.rm, self, light=light
            )
            self.robots.append(robot)
        self.next_robot_id += 1
        return robot

    def update_sp_matrix(self, robot, next_pos):
        current_x, current_y = self.position_to_matrix_coordinate(robot.position)
        next_x, next_y = self.position_to_matrix_coordinate(next_pos)

        try:
            # Only try to remove the robot if it exists at the current position
            if robot in self.sp_matrix[current_x][current_y]:
                self.sp_matrix[current_x][current_y].remove(robot)

            # Add the robot to the new position
            self.sp_matrix[next_x][next_y].append(robot)

        except ValueError:
            print(f"Attempted to remove robot not present at ({current_x}, {current_y})")
        except IndexError:
            print(f"Attempted to access out-of-bounds index ({next_x}, {next_y})")

    def position_to_matrix_coordinate(self, position):
        (x, y) = position - self.min_point
        if x < 0:
            x = 0
        elif x > self.operation_room[0]:
            x = self.operation_room[0]
        if y < 0:
            y = 0
        elif y > self.operation_room[1]:
            y = self.operation_room[1]
        return (int(x), int(y))

    def run_step(self):
        """
        Executes one single iteration of the algorithm (one LCM-Cycle [Look-Compute-Move]).
        """
        self.compute_next_positions()

        finished = False
        if self.abort_when_execution_finished:
            prev_pos = []
            curr_pos = []
            for robot in self.robots:
                prev_pos.append(robot.position)
                robot.move()
                curr_pos.append(robot.position)
            if self.RobotClass.check_execution_finished(prev_pos, curr_pos):
                finished = True
        else:
            for robot in self.robots:
                robot.move()

        if self.timestep >= self.max_iterations:
            finished = True

        if finished:
            self.final_state = True
            if not self.final_timestep:
                self.final_timestep = self.timestep
        self.timestep += 1

    def get_next_position(self):
        pos = []
        for r in self.robots:
            if self.rm.luminous:
                r.next_position, r.next_light = r.look_compute()
            else:
                r.next_position = r.look_compute()
            pos.append(r.next_position)
        return pos

    def compute_next_positions(self):

        def compute_next_position(robot, rm):
            if rm.luminous:
                robot.next_position, robot.next_light = robot.look_compute()
            else:
                robot.next_position = robot.look_compute()

        class RobotNextPositionThread(Thread):
            def __init__(self, robot, rm):
                super().__init__()
                self.robot = robot
                self.rm = rm

            def run(self):
                thread_lock.acquire()
                compute_next_position(robot, self.rm)
                thread_lock.release()

        if self._parallelize:
            thread_lock = threading.Lock()
            threads = []
            for robot in self.robots:
                thread = RobotNextPositionThread(robot, self.rm)
                thread.start()
                threads.append(thread)

            for t in threads:
                t.join()
        else:
            for r in self.robots:
                compute_next_position(r, self.rm)

            # processes = []
            #for r in self.robots:
            #    self.pos.append(Process(target=compute_next_position, args=(r, self.rm)))

            # for p in processes:
            #     p.start()

            # for p in processes:
            #     p.join()

    def run(self):
        """
        Executes infinite many LCM-Cycles.
        """
        # TODO maybe implement a holding condition
        while 1:
            self.run_step()

    def debug_labels(self):
        label = None
        for r in self.robots:
            label = r.get_debug_labels()
        return label

    def debug_plot_list(self):
        list = None
        for r in self.robots:
            list = r.debug_plot_list()
        print(list)
        return list

    def __str__(self):
        s = "Timestep: " + str(self.timestep) + " ---------------\n"
        for robot in self.robots:
            s += str(robot) + "\n"
        return s

    def compute_neighborhood(self, r, viewing_range=None):
        """
        Computes the neighbored robots of the given robot based on the viewing range given from the Robotmodel.
        :param r: the robot for which we want to compute its neighborhood
        :return: list of neighbored robots based on the viewing range
        """
        neighborhood = []

        vr_type = self.rm.viewing_range_type
        if viewing_range is None:
            viewing_range = self.rm.viewing_range

        if viewing_range == np.inf:
            return self.robots.copy()

        if self.rm.dimensions == 2 and self.optimize:
            # use 2D optimization with spatial matrix
            start_coor = self.position_to_matrix_coordinate(
                r.position - self.rm._vr_vector
            )
            end_coor = self.position_to_matrix_coordinate(
                r.position + self.rm._vr_vector
            )

            for i in range(start_coor[0], end_coor[0] + 1):
                for j in range(start_coor[1], end_coor[1] + 1):
                    robots = self.sp_matrix[i][j]
                    for rb in robots:
                        if rb != None and (
                                vr_type == "square"
                                or (vr_type == "circle" and r.distance(rb) <= viewing_range)
                        ):
                            neighborhood.append(rb)
        else:
            # use not optimized variant where the distance to EVERY other robot is measured// O(n)
            if vr_type == "circle":
                for rb in self.robots:
                    if r.distance(rb) <= viewing_range:
                        neighborhood.append(rb)
            elif vr_type == "square":
                pos_min = r.position - self.rm._vr_vector
                pos_max = r.position + self.rm._vr_vector
                neighborhood = self.get_robots_in_rectangle(pos_min, pos_max)
            else:
                raise ValueError("Viewing Range Type not supported.")
        return neighborhood

    def get_pos(self, pos):
        """
        Returns all robots which are on the given position (2D).
        :param pos: The position we want to query.
        :return: List of robots who are located on the given coordinate.
        """
        coor = pos - self.min_point
        if self.optimize:
            try:
                rb_list = self.sp_matrix[int(coor[0])][int(coor[1])]
                result = []
                for r in rb_list:
                    if all(r.position == pos):
                        result.append(r)
                return result
            except IndexError:
                return []
        else:
            result = []
            for r in self.robots:
                if all(r.position == pos):
                    result.append(r)
            return result
        # TODO test_match_pattern fails with the current implementation, but it COULD be an error with the test
        # following implementation leads to a successful test but at cost of runtime
        # return self.get_robots_in_rectangle(pos, pos)

    def get_robots_in_rectangle(self, pos_min, pos_max):
        # TODO use the spatial matrix for 2D case
        neighborhood = []
        pos_min = np.array(pos_min)
        pos_max = np.array(pos_max)
        for rb in self.robots:
            if all(rb.position >= pos_min) and all(rb.position <= pos_max):
                neighborhood.append(rb)
        return neighborhood
