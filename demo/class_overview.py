# Core classes for the main functionality
from PyQt5.QtWidgets import QApplication

from simulator import Robot, Swarm, Robotmodel

# Some utility functions, for example to create a rectangle formed robot swarm
import utility as util

# We use numpy for our vectors so we need to import it for vector computations
import numpy as np

# imports to execute the GUI
from simulator import RobotSimulator
from PyQt5 import QtWidgets
import sys

# A few so far implemented algorithms
from algorithms import GoToAvgPosRobot, RandomMoveRobot, MoveNorthRobot, DontMoveRobot, GoToCenterRobot, \
    CircleFormationRobot, TriangleGridFormationRobot, ApproxTriangleGridFormationRobot


# DEMO


# Let us define our own robot!
# We have access to a few useful functions and parameters
# The position of the robot can be accessed by self.position

class OurCoolRobot(Robot):

    # you probably don't need to overwrite the init method in your algorithm
    def __init__(self,
                 id=None,  # the ID
                 position=(None, None),  # the initial position of a robot
                 rm=None,  # the robot model of this robot
                 swarm=None,  # the swarm, where a robot is initialized to
                 light="",  # the initial light, only needed when luminous=True in the robotmodel
                 my_own_parameter_go_up=True):  # you can add parameters needed for your algorithm
        super().__init__(id, position, rm, swarm, light)
        self.go_up = my_own_parameter_go_up

    # the most important method is look_compute. You have to override it with
    # the local computation of the target point.
    # It returns a position, where the robot will move to in the move phase.
    # note, that the look_compute method should be without side effects (not change any variable of the robot).
    # when luminous=True in the robotmodel, look_compute should return position, light. light is a string.
    # the of the robot will be changed to this light during the move phase.
    def look_compute(self):
        our_position = self.position

        # this is NOT(!!!) allowed, because it changes the robot.
        # if this is needed for your algorithm, you need to use a luminous robotmodel and keep this status
        # with the light.
        # in luminous here should be: next_light = self.light
        for coor in our_position:
            if coor == 100:
                self.go_up = False  # in the luminous model this this should be: next_light = "go_down"
            elif coor == 0:
                self.go_up = True  # luminous: next_light = "go_down"

        # gives all robots inside a range of self.rm.viewing_range
        neighbors = self.compute_neighborhood()

        if len(neighbors) > 0:
            # gives the distance to one neighbor
            d = self.distance(neighbors[0])
        else:
            d = 1

        some_change_vector = np.array((d, d))
        if not self.go_up:
            some_change_vector = -some_change_vector  # yes, numpy supports that
        target_coordinate = our_position + some_change_vector

        # reduces the movement distance according to limit circles. Is an effective method to keep the connectivity
        # but you dont have to use it, some algorithms naturally keep connectivity
        target_coordinate = self.all_limit_circles(target_coordinate)

        return target_coordinate  # luminous: return target_coordinate, next_light

    # this method should be implemented, when the algorithms needs a certain robot model.
    # otherwise the default robot model is inherited from Robot
    @staticmethod
    def get_default_robot_model():
        # you should simple update the default robot model of Robot, this way you do not forget to set any
        # important parameters in the initialization
        robot_rm = Robot.get_default_robot_model()

        # in the robot model used for updating the other one, only the parameters you like to override need
        # to be set, all others can be None
        update_rm = Robotmodel(
            viewing_range=2,  # the viewing range, int or float > 0
            dimensions=None,  # the dimension, int > 0. Should be 2, otherwise the visualization is not supported
            viewing_range_type=None,  # can be "circle" or "square"
            time_model=None,  # currently only "fsync" is supported
            grid=None,  # when grid=True, the positions of robots must allways be integers
            debug=None,  # when debug=False, robot should not make print statements
            luminous=None,  # defines, whether robots have lights. See demo of look_compute above.
            initial_light=None,  # if not otherwise specified are robot initialized with this light
            limit_circle_size=None,  # defines the connectivity range, when limit circles are used
        )

        # update the robot model
        robot_rm.__update__(update_rm)
        return robot_rm

    # this should be implemented, when some debug output (or additional information nice for a presentation)
    # are needed in the plot.
    def get_debug_plot(self, level):
        # the implementation of Robot returns a line from the robot to the target point when level=1
        if level <= 1:
            return super(OurCoolRobot, self).get_debug_plot(level)

        point1 = self.position + (0.2, 0)
        point2 = self.position + (0, 0.2)
        point3 = self.position + (0.2, 0.2)
        if level == 2:
            # the return should always be a list [list-of-x-coordinates, list-of-y-coordinates, string-for-matplotlib]
            return [[point1[0], point2[0], point3[0]], [point1[1], point2[1], point3[1]], "oy"]
            # this plots the points point1, point2 and point3 as yellow points
            # a few matplotlib-strings:
            #       "oy": yellow points ('y' for yellow, 'o' for point)
            #       "-r": red lines ('r' for red, '-' for line)
            #       "ob": blue points
            #       "-g": green lines

        # get_plot_coordinates returns x and y coordinates as a list
        # so level == 3 returns the same as level == 2
        some_point_plot = self.get_plot_coordinates(point1, point2, point3) + ["oy"]
        if level == 3:
            return some_point_plot

        # you can also plot circles, for example the viewing range around a robot
        # get_circle_plot returns x and y coordinates of a circle defined by radius and center
        viewing_range_plot = self.get_circle_plot(self.rm.viewing_range, self.position) + ["-r"]
        if level == 4:
            return viewing_range_plot

        if level == 5:
            # you can also return multiple lists of the format combined,
            # best view the definition of matplotlib.pyplot.plot() for correct arguments
            # the output of this function is directly used as input for plot()
            return viewing_range_plot + some_point_plot  # [list-x, list-y, "-r", list-x, list-y, "oy"]

        # dont forget to return something for a higher level than implemented, otherwise this may case an error
        return []

    # this should be implemented, when the execution should stop at some point. By default it is inherited form Robot,
    # the execution stops if no robot moves at all.
    # here it is overridden to stopping, when the summed movement is smaller than 0.01
    # when swarm has set abort_when_execution_finished=True, the execution is stopped when this method returns true.
    @staticmethod
    def check_execution_finished(previous_positions, current_positions, previous_lights=None, current_lights=None):
        return util.AbortCondition.abort_when_summed_movement_smaller_threshold(previous_positions,
                                                                                current_positions, 0.01)


# an example for a luminous robot
class OurCoolLuminousRobot(Robot):

    # see above documentation for default robot model
    def get_default_robot_model():
        rm = OurCoolRobot.get_default_robot_model()
        rm.__update__(Robotmodel(luminous=True))
        return rm

    # this method returns a plot which is always plotted additional to the robot points. This can e.g. a rectangle,
    # which exist globally for the algorithm
    @staticmethod
    def get_algorithm_specific_global_plot(swarm):
        # an any point the following dict can be used to define global information for the algorithm which can
        # which be accessed by all robots via the (there it is self.swarm.global_algorithm_information)
        # see also the example of Swarm 's3' below how it can be used
        the_dict = swarm.global_algorithm_information
        if "rectangle" in the_dict:
            rectangle_coords = the_dict["rectangle"]
            # to draw the rectangle complete
            rectangle_coords = rectangle_coords + [rectangle_coords[0]]
            # the rectangle is printed with black lines
            # the return must be of the same type as "get_debug_plot", see above
            return Robot.get_plot_coordinates(*rectangle_coords) + ["-k"]
        else:  # the swarm has no rectangle, so nothing is plotted
            return []

    # returns the color of the robot in the luminous model, color coding is from pyplot.plot (see "get_debug_plot" as
    # example). The return is one string for the color. (e.g. 'r' for red, 'b' for blue, 'y' for yellow, 'g' for green,
    # 'k' for black, '' for default)
    def get_plot_color(self):
        if self.light == "red":
            return "r"
        if self.light == "blue":
            return "b"
        if self.light == "init":
            return "y"
        return ""

    # the look compute method must return a light
    def look_compute(self):
        pos = super(OurCoolLuminousRobot, self).look_compute()
        return pos, self.light


# define the coordinates for the robots according to the following pattern:
coordinates1 = [(1, 1), (2, 3), (3, 3)]

# for easy usage you can also generate a swarm of a particular size with the following methods:

# this generates a swarm where all robots are distributed on the boundary of a rectangle with distances of 1 between
# robots
coordinates2 = util.SwarmCoordinates.rectangle_swarm_empty_middle(x_length=10, y_length=20)

# this generates robots on random positions inside a rectangle of given size. Note, that the positons
# are not necessary connected (i.e. withing viewing range of other robots)
coordinates3 = util.SwarmCoordinates.random_swarm_not_connected(x_max=5, y_max=5, n=100)

# similar to the method above, but generates a connected swarm
# (this has currently performance issues)
# coordinates4 = util.SwarmCoordinates.random_swarm(x_max=5, y_max=5, n=100,
#                                              viewing_range=OurCoolRobot.get_default_robot_model().viewing_range)


# initialize a swarm
s = Swarm(robot_coordinates=coordinates3,
          RobotClass=OurCoolRobot,  # we have to give the class as an argument
          optimize=True,  # this optimize the runtime for compute_neighborhood, should be true for large swarms
          robot_lights=None,  # a list of light can be given, one for each coordinate to initialize the robots
          abort_when_execution_finished=True,  # when this is True, the execution is finished when
          # RobotClass.check_execution_finished returns True (see there).
          # when it is False, the execution will run infinitely
          )

update_rm = Robotmodel(viewing_range=5)
s2 = Swarm(robot_coordinates=coordinates1,
           RobotClass=OurCoolRobot,
           rm=update_rm,  # you can give a robot model here to update the default robot model temporarily
           optimize=True
           )

# for testing you can run the swarm manually. This performs one look-compute-move cycle
s2.run_step()

coordinates5 = [(1, 1), (2, 3), (3, 3), (4, 4)]
lights5 = ["init", "red", "blue", "init"]

s3 = Swarm(robot_coordinates=coordinates5,
           robot_lights=lights5,
           RobotClass=OurCoolLuminousRobot,  # we have to give the class as an argument
           )
s3.global_algorithm_information["rectangle"] = [(0, 0), (0, 5), (5, 5), (5, 0)]

# Now we can make our swarm run by s.run_step() for single steps or by s.run() for infinite many steps
# but so far we won't see anything
# To make the robots visible you can make use of our GUI!

# this are some lines of codes needed, otherwise it will crash under linux (not ask why...)
if __name__ == '__main__':
    app = QApplication(sys.argv)
    form = RobotSimulator(swarm=s3,
                   time_offset=100,  # the time to wait between two rounds while "run"
                   debug_level=1,  # here you can specify the debug level, the output is generated for each robot r
                   # in r.get_debug_plot()
                   debug_ids=None,  # here you can specify, for which robots the debug output should be generated
                   # if debug_ids=None the debug infos are printed for every robot
                   dynamic=False,  # with dynamic=False will the plot not change its size, with True will it always fit
                   # best for the points (this is good to see all positions, but it is hard to track the
                   # movement of robots between round)
                   xlimit=(-2, 7),  # can optionally be set to define the plot area
                   # ylimit=(-2,7),
                   )
    form.show()
    sys.exit(app.exec_())
