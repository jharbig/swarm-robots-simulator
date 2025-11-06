from matplotlib import pyplot as plt
from simulator import Swarm, Robot, Robotmodel
import utility as util
from algorithms import *
import warnings
from students.Tim.near_gathering.near_gathering_robot import NearGatheringRobot as NearGatheringRobot
from presentations.get_to_know_hni_presentation.get_to_know_hni_robots import WallEMover
from presentations.near_gathering_presentation.near_gathering_presenter_robot import NearGatheringPresenterRobot, \
    NearGatheringGoToDiameterRobot, NearGatheringAndCircleFormation


def warn(message):
    warnings.warn(message)
    print("\n    Warning: " + message, end="")


def execute_algorithm_with_asserts(RobotClass, with_warning=True, coordinates=None, execution_steps=4):

    # check robot model
    rm = RobotClass.get_default_robot_model()
    assert isinstance(rm, Robotmodel)
    assert not rm.robot_model_is_used_only_for_update
    if with_warning and RobotClass.get_default_robot_model == Robot.get_default_robot_model:
        warn("The method 'get_default_robot_model' of " +
                      RobotClass.__name__ + " is inherited by Robot")

    # check execution finished
    if with_warning and RobotClass.check_execution_finished == Robot.check_execution_finished:
        warn("The method 'check_execution_finished' of " +
                      RobotClass.__name__ + " is inherited by Robot")
    if rm.luminous:
        lights = [rm.initial_light]
    else:
        lights = None
    check_result = RobotClass.check_execution_finished([(0,0)], [(0,0)], lights, lights)
    # assert type(check_result) is bool  # does not work because of numpy.bool...
    if with_warning and not check_result:
        warn(
            "The execution finished check of " + RobotClass.__name__ + " may not terminate.")

    coordinates1 = util.SwarmCoordinates.random_swarm_not_connected(5, 5, 10)
    coordinates2 = util.SwarmCoordinates.random_swarm_not_connected(5, 5, 10)
    if rm.luminous:
        lights = [rm.initial_light for _ in coordinates2]
    else:
        lights = None
    check_result = RobotClass.check_execution_finished(coordinates1, coordinates2, lights, lights)
    # assert type(check_result) is bool
    if with_warning and check_result:
        warn(
            "The execution finished check of " + RobotClass.__name__ + " may terminate to early.")

    # check name
    assert type(RobotClass.name) is str
    if with_warning and RobotClass.name == super(RobotClass, RobotClass).name:
        warn(
            "The name of " + RobotClass.__name__ + " is not set.")

    if coordinates is None:
        coordinates = [(1, 1), (2, 2), (1, 2)]

    # check init
    s = Swarm(coordinates, RobotClass=RobotClass, optimize=True)
    s_non_opt = Swarm(coordinates, RobotClass=RobotClass, optimize=False)

    # execute algorithm for a few rounds and check plots
    for _ in range(execution_steps):

        # check debug plot levels 0-9
        for level in range(10):
            for r in s.robots:
                args = r.get_debug_plot(level)
                #print(args)
                plt.plot(*args)

        # check algorithm specific plot
        args = Robot.get_algorithm_specific_global_plot(s)
        plt.plot(*args)

        # check robot color
        for r in s.robots:
            color_str = r.get_plot_color()
            r_plot = Robot.get_plot_coordinates(r.position) + ["o" + color_str]
            #print(r_plot)
            plt.plot(*r_plot)

        # perform look compute move cycles
        s.run_step()
        s_non_opt.run_step()

    # check special configurations
    all_robots_on_same_pos = [(0,0), (0,0), (0,0), (0,0)]
    s = Swarm(all_robots_on_same_pos, RobotClass=RobotClass, optimize=True)
    s.run_step()

    only_one_robot = [(0, 0)]
    s = Swarm(only_one_robot, RobotClass=RobotClass, optimize=True)
    s.run_step()



def test_triangle_plot_robot():
    execute_algorithm_with_asserts(TriangleGridFormationRobot)

def test_approx_triangle_plot_robot():
    execute_algorithm_with_asserts(ApproxTriangleGridFormationRobot)

def test_oblivious_grid():
    coord = util.SwarmCoordinates.rectangle_swarm_empty_middle(5,5)
    execute_algorithm_with_asserts(ObvGathGrid, coordinates=coord, execution_steps=5)

def test_go_to_center():
    execute_algorithm_with_asserts(GoToCenterRobot)

def test_go_to_average():
    execute_algorithm_with_asserts(GoToAvgPosRobot, with_warning=False)

def test_move_north():
    execute_algorithm_with_asserts(MoveNorthRobot, with_warning=False)

def test_circle_formation():
    execute_algorithm_with_asserts(CircleFormationRobot)

def test_line_formation_robot():
    execute_algorithm_with_asserts(LineFormationRobot)

def test_max_line_formation():
    execute_algorithm_with_asserts(MaxLineFormationRobot)

def test_random_move():
    execute_algorithm_with_asserts(RandomMoveRobot, with_warning=False)

def test_near_gathering_robot():
    execute_algorithm_with_asserts(NearGatheringRobot)

def test_dont_move_robot():
    execute_algorithm_with_asserts(DontMoveRobot, with_warning=False)

def test_wall_e_mover():
    execute_algorithm_with_asserts(WallEMover, with_warning=False)

def test_near_gathering_presenter_robot():
    execute_algorithm_with_asserts(NearGatheringPresenterRobot, with_warning=True)

def test_near_gathering_diameter_robot():
    execute_algorithm_with_asserts(NearGatheringGoToDiameterRobot, with_warning=False)

def test_near_gathering_circle_robot():
    execute_algorithm_with_asserts(NearGatheringAndCircleFormation, with_warning=False)