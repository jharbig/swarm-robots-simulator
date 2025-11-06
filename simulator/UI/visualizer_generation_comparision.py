from algorithms import *
from simulator import Swarm, Robotmodel
from simulator.secondary_visualizer import Second_Visualizer
from students.Marcel.dispersion_polygons_new import DispersionRobot
from students.Tim.near_gathering.near_gathering_robot import NearGatheringRobot
import utility as util
import numpy as np


def chain_formation():
    rand_coordinates = [(0.26983066422947233, 0.9426227958425498), (3.71122652126006, 4.849188467068409),
                        (0.8762976272933015, 2.3555984391282814), (4.692482784126461, 0.9000621306261314),
                        (0.498827038872211, 0.16812668992794766), (0.5728110891805605, 1.7106567778478392),
                        (2.3580037495202717, 4.2568249103663645), (2.1002712321406225, 0.8232613404416195),
                        (3.3762017367628823, 1.109471033319049), (4.311973523891884, 2.17940729638864)]

    s = Swarm(robot_coordinates=rand_coordinates, RobotClass=ChainFormationRobot)
    v = Second_Visualizer(
        # script_dict=script_dict,
        swarm=s,
        time_offset=100,
        debug_level=2,
        debug_ids=None,
        dynamic=False,
        xlimit=(-2, 7),
        ylimit=(-2, 7),
    )
    v.algo_name = "Chain Formation"
    v.timesteps_over_finished = 10
    return v


def circle_formation():
    rand_coordinates = util.SwarmCoordinates.random_swarm_not_connected(5, 5, 50)

    s = Swarm(robot_coordinates=rand_coordinates, RobotClass=CircleFormationRobot)
    v = Second_Visualizer(
        # script_dict=script_dict,
        swarm=s,
        time_offset=100,
        debug_level=2,
        debug_ids=None,
        dynamic=False,
        xlimit=(-2, 7),
        ylimit=(-2, 7),
    )
    v.algo_name = "Circle Formation (not evenly spread)"
    v.timesteps_over_finished = 10
    return v


def circle_formation_even():
    rand_coordinates = util.SwarmCoordinates.random_swarm_not_connected(5, 5, 50)

    s = Swarm(robot_coordinates=rand_coordinates, RobotClass=UniformCircleFormationRobot)
    v = Second_Visualizer(
        # script_dict=script_dict,
        swarm=s,
        time_offset=100,
        debug_level=2,
        debug_ids=None,
        dynamic=False,
        xlimit=(-2, 7),
        ylimit=(-2, 7),
    )
    v.algo_name = "Circle Formation (evenly spread)"
    v.timesteps_over_finished = 10
    return v


def fill_polygon_with_grid():
    coordinates11 = [(2 + x / 10, 2) for x in range(34)]
    shape11 = [[1, 0.9], [1, 3], [3, 5], [7.6, 5], [9, 3], [4, 1]]  # deformed standard polygon with right flank
    s3 = Swarm(robot_coordinates=coordinates11, RobotClass=DispersionRobot,
               rm=Robotmodel(viewing_range=1, luminous=True, initial_light="init"))
    s3.global_algorithm_information["rectangle"] = shape11
    v = Second_Visualizer(swarm=s3, time_offset=100, debug_level=2, debug_ids=None, dynamic=False, xlimit=(0, 10),
                          ylimit=(0, 6))
    v.algo_name = "Grid in a Polygon"
    v.timesteps_over_finished = 10
    return v


def go_to_center_random():
    rand_coordinates = util.SwarmCoordinates.random_swarm_not_connected(10, 5, 50)
    s = Swarm(robot_coordinates=rand_coordinates, RobotClass=GoToCenterRobot)
    v = Second_Visualizer(swarm=s, time_offset=100, debug_level=2, debug_ids=None, dynamic=False, xlimit=(0, 3),
                          ylimit=(0, 3))
    v.algo_name = "Go To Center Gathering"
    v.timesteps_over_finished = 10
    return v


def Max_chain_formation():
    rand_coordinates = [(1.0305829687102368, 1.762073048703849), (4.608343858428864, 3.1416240661559423),
                        (1.5243198227404982, 3.9941140090743907), (2.0737247688993143, 4.922351090058709),
                        (1.52208569419968, 4.020295898300657), (2.7217003570764304, 1.1179144435467907),
                        (4.678507423937541, 1.2226679778400946), (4.482044358445895, 0.13550448564673745),
                        (3.6027667860861694, 4.105290347345051), (1.990692089063712, 0.8745746045071662)]

    s = Swarm(robot_coordinates=rand_coordinates, RobotClass=MAXChainFormationRobot)
    v = Second_Visualizer(
        # script_dict=script_dict,
        swarm=s,
        time_offset=100,
        debug_level=2,
        debug_ids=None,
        dynamic=False,
        xlimit=(-2, 7),
        ylimit=(-2, 7),
    )
    v.algo_name = "MAX Chain Formation"
    v.timesteps_over_finished = 10
    return v


def triangle_grid_visualizer_triangles_drawn():
    rand_coordinates = util.SwarmCoordinates.random_swarm_not_connected(5, 5, 100)
    s = Swarm(robot_coordinates=rand_coordinates, RobotClass=ApproxTriangleGridFormationRobot, max_iterations=60)
    v = Second_Visualizer(swarm=s, time_offset=100, debug_level=2, debug_ids=None, dynamic=False, xlimit=(-2, 7),
                          ylimit=(-2, 7))
    v.algo_name = "Diamond Grid Formation - local triangles shown"
    v.timesteps_over_finished = 10
    return v


def triangle_grid_visualizer_violent():
    rand_coordinates = util.SwarmCoordinates.random_swarm_not_connected(5, 5, 100)
    s = Swarm(robot_coordinates=rand_coordinates, RobotClass=TriangleGridFormationRobot, max_iterations=400)
    v = Second_Visualizer(swarm=s, time_offset=100, debug_level=2, debug_ids=None, dynamic=False, xlimit=(-5, 10),
                          ylimit=(-2, 7))
    v.algo_name = "Diamond Grid Formation - no smoothing"
    v.timesteps_over_finished = 10
    return v


def go_to_center_with_sec_drawn():
    rand_coordinates = util.SwarmCoordinates.random_swarm_not_connected(5, 5, 100)
    s = Swarm(robot_coordinates=rand_coordinates, RobotClass=GoToCenterRobot)
    v = Second_Visualizer(swarm=s, time_offset=1000, debug_level=3, debug_ids=[1, 2, 3], dynamic=False, xlimit=(-2, 7),
                          ylimit=(-2, 7))
    v.algo_name = "Go To Center Gathering"
    v.timesteps_over_finished = 1
    return v


def collisionless_go_to_center():
    rand_coordinates = util.SwarmCoordinates.random_swarm_not_connected(10, 10, 30)
    s = Swarm(robot_coordinates=rand_coordinates, RobotClass=NearGatheringRobot, max_iterations=60)
    v = Second_Visualizer(swarm=s, time_offset=100, debug_level=2, debug_ids=None, dynamic=False, xlimit=(-2, 12),
                          ylimit=(-2, 12))
    v.algo_name = "Collisionless Go To Center Gathering"
    v.timesteps_over_finished = 10
    return v


def oblivious_gather_rectangle():
    rectangle_coordinates = util.SwarmCoordinates.rectangle_swarm_empty_middle(30, 30)
    s = Swarm(robot_coordinates=rectangle_coordinates, RobotClass=ObvGathGrid, max_iterations=136)
    v = Second_Visualizer(swarm=s, time_offset=100, debug_level=0, debug_ids=None, dynamic=False, xlimit=(-4, 34))
    v.algo_name = "Gathering on a Grid"
    v.timesteps_over_finished = 10
    return v


def oblivious_gather_rectangle_slow():
    rectangle_coordinates = util.SwarmCoordinates.rectangle_swarm_empty_middle(10, 10)
    s = Swarm(robot_coordinates=rectangle_coordinates, RobotClass=ObvGathGrid, max_iterations=12)
    v = Second_Visualizer(swarm=s, time_offset=500, debug_level=0, debug_ids=None, dynamic=False, xlimit=(-2, 12))
    v.algo_name = "Gathering on a Grid"
    v.timesteps_over_finished = 2
    return v


def oblivious_gather_arbitrary():
    coord = [(-1, 8), (4, 9), (5, 4), (5, 7), (8, 9), (9, 8), (8, 6), (2, 2), (1, 0), (10, 9), (1, 9), (2, 8), (6, 2),
             (7, 7), (6, 5), (6, 8), (-1, 7), (4, 2), (3, 3), (3, 9), (5, 6), (4, 8), (5, 3), (5, 9), (9, 7), (0, 1),
             (8, 8), (2, 4), (1, 2), (1, 8), (7, 9), (6, 7), (7, 6), (-1, 9), (-1, 6), (3, 2), (5, 2), (4, 4), (3, 8),
             (5, 5), (0, 0), (5, 8), (9, 9), (1, 1), (8, 7), (0, 9), (2, 3), (10, 10), (2, 9), (6, 6), (6, 9), (7, 8)]
    s = Swarm(robot_coordinates=coord, RobotClass=ObvGathGrid, max_iterations=12)
    v = Second_Visualizer(swarm=s, time_offset=500, debug_level=0, debug_ids=None, dynamic=False, xlimit=(-2, 12))
    v.algo_name = "Gathering on a Grid"
    v.timesteps_over_finished = 2
    return v


def line_formation():
    rand_coordinates = util.SwarmCoordinates.random_swarm_not_connected(5, 5, 100)
    s = Swarm(robot_coordinates=rand_coordinates, RobotClass=LineFormationRobot, max_iterations=200)
    v = Second_Visualizer(swarm=s, time_offset=100, debug_level=0, debug_ids=[1], dynamic=False, xlimit=(-2, 7),
                          ylimit=(-2, 7))
    v.algo_name = "Line Formation"
    v.timesteps_over_finished = 10
    return v


def max_line_formation():
    rand_coordinates = util.SwarmCoordinates.random_swarm_not_connected(3, 3, 20)
    s = Swarm(robot_coordinates=rand_coordinates, RobotClass=MaxLineFormationRobot, max_iterations=200)
    v = Second_Visualizer(swarm=s, time_offset=100, debug_level=0, debug_ids=[1], dynamic=False, xlimit=(-10, 10),
                          ylimit=(-10, 10))
    v.algo_name = "Max Line Formation"
    v.timesteps_over_finished = 10
    return v


def fill_polygon_with_grid_random():
    rand_coordinates = util.SwarmCoordinates.random_swarm_not_connected(3, 3, 34)
    plus_coord = np.array((3, 2))
    for i in range(len(rand_coordinates)):
        rand_coordinates[i] = plus_coord + rand_coordinates[i]
    # coordinates11 = [(2 + x / 10, 2) for x in range(34)]
    shape11 = [[1, 0.9], [1, 3], [3, 5], [7.6, 5], [9, 3], [4, 1]]  # deformed standard polygon with right flank
    s3 = Swarm(robot_coordinates=rand_coordinates, RobotClass=DispersionRobot,
               rm=Robotmodel(viewing_range=1, luminous=True, initial_light="init"))
    s3.global_algorithm_information["rectangle"] = shape11
    v = Second_Visualizer(swarm=s3, time_offset=200, debug_level=0, debug_ids=None, dynamic=False, xlimit=(0, 10),
                          ylimit=(0, 6))
    v.algo_name = "Grid in a Polygon"
    v.timesteps_over_finished = 10
    return v
