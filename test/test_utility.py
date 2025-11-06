import utility as util
from simulator import Swarm, Robot

def test_rectangel_swarm_empty_middel():
    coord = [(0,0),(1,0),(2,0),(3,0),(3,1),(3,2),(2,2),(1,2),(0,2),(0,1)]
    assert coord == util.SwarmCoordinates.rectangle_swarm_empty_middle(4,3)

def test_random_swarm_not_connected():
    coord = util.SwarmCoordinates.random_swarm_not_connected(2,2,100)
    for c in coord:
        assert 0 <= c[0] <= 2
        assert 0 <= c[1] <= 2

def test_sort_robots_by_id():
    coord = [(0, 0), (1, 0), (2, 0), (3, 0), (3, 1), (3, 2), (2, 2), (1, 2), (0, 2), (0, 1)]
    s = Swarm(robot_coordinates=coord, RobotClass=Robot)
    robots = s.robots
    robots = robots[::-1]
    assert robots != s.robots
    robots = util.sort_robots_by_id(robots)
    assert robots == s.robots