from students.Tim.near_gathering.near_gathering_robot import NearGatheringRobot
from simulator import Swarm
from utility import SwarmCoordinates


def test_smaler_circle():
    """
    Test, that distance get smaler after first step
    """

    x_limit = 3
    y_limit = 3
    coordinates = SwarmCoordinates.rectangle_swarm_empty_middle(x_limit, y_limit)

    s = Swarm(robot_coordinates=coordinates,
              RobotClass=NearGatheringRobot,  # we have to give the class as an argument
              )

    max_dist_first = 0
    for robot1 in s.robots:
        for robot2 in s.robots:
            if robot1 != robot2:
                max_dist_first = max(NearGatheringRobot.get_distance(robot1.position, robot2.position), max_dist_first)
                assert max_dist_first > 0
    s.run_step()
    max_dist_second = 0
    for robot1 in s.robots:
        for robot2 in s.robots:
            if robot1 != robot2:
                max_dist_second = max(NearGatheringRobot.get_distance(robot1.position, robot2.position), max_dist_second)
                assert max_dist_second > 0

    assert max_dist_first>max_dist_second

