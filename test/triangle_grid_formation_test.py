from algorithms import TriangleGridFormationRobot
from simulator import Swarm
import utility as util


def test_nearest_neighbor_and_second_triangle_robot():
    coord = [(0,0),(2,0),(1,1),(1,0.9), (0.8,1),(0,2), (0.85, -1)]
    s = Swarm(robot_coordinates=coord, RobotClass=TriangleGridFormationRobot)
    r = s.robots[0]
    n = r.get_nearest_neighbor()
    assert all(n.position == (0.8, 1))

    assert r.distance(s.robots[3]) > r.distance(s.robots[6])
    assert all(r.get_second_triangle_robot(n).position == (1, 0.9))

def test_get_centroid():
    coord = [(0, 0), (1, 1), (5, 5)]
    s = Swarm(robot_coordinates=coord, RobotClass=TriangleGridFormationRobot)
    assert all(TriangleGridFormationRobot.get_centroid(*s.robots) == (2, 2))


def test_get_orthogonal_point_on_line():
    ort = TriangleGridFormationRobot.get_orthogonal_projected_point_one_line((2, 2), (4, 2), (3, 1))
    #print(ort)
    assert all(ort == (3,2))

def test_look_compute():
    coordinates = util.SwarmCoordinates.random_swarm_not_connected(5, 5, 20)
    s = Swarm(coordinates, TriangleGridFormationRobot)
    for _ in range(50):
        s.run_step()
        for r in s.robots:
            r.get_debug_plot(10)
