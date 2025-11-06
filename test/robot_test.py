from simulator import Robot, Robotmodel, Swarm
import utility as util
from algorithms import MoveNorthRobot, TriangleGridFormationRobot, ObvGathGrid, GoToCenterRobot
import random, math, pytest
import matplotlib.pyplot as plt
# import pytest


def test_init():
    """
    Tests the constructor of the class "DefaultRobot"
    """
    with pytest.raises(ValueError): # test if 3D coordinates fail in 2D environment
        Robot(position=(1, 1, 3))

    with pytest.raises(ValueError): # test if floating point coordinates fail on the grid
        Robot(position=(1, 1.3), rm=Robotmodel(grid=True))

    with pytest.raises(TypeError): # test if a robot model, which is not of type "Robotmodel", fails
        Robot(rm=3)


def test_distance():
    """
    Tests the distance method within the "DefaultRobot" class
    """
    for _ in range(10):
        x1 = random.randint(0,1000)
        y1 = random.randint(0,1000)
        r1 = Robot(1, (x1, y1))

        x2 = random.randint(0,1000)
        y2 = random.randint(0,1000)
        r2 = Robot(2, (x2, y2))

        sqrt = math.sqrt((x1-x2)**2 + (y1-y2)**2)
        assert r1.distance(r2) == sqrt


def test_neighborhood_circle():
    """
    Tests the neighborhood method within the "DefaultRobot" class
    """
    coordinates = [(1,1), (2,2), (3,3), (1,3), (2,4), (3,4),(3,5),(3,6)]
    s = Swarm(coordinates, rm=Robotmodel(viewing_range=1.5))
    neighbors = s.robots[1].compute_neighborhood()
    x = util.robot_ids(neighbors)
    x.sort()
    assert x == [0, 1, 2, 3]

def test_neighborhood_square():
    coordinates = [(1,1), (2,2), (3,3), (1,3), (2,4), (3,4),(3,5),(3,6)]
    s = Swarm(coordinates, rm=Robotmodel(viewing_range=1,viewing_range_type='square'))
    neighbors = s.robots[1].compute_neighborhood()
    x = util.robot_ids(neighbors)
    x.sort()
    assert x == [0, 1, 2, 3]

def test_limit_circle():
    coordinates = [(1,1),(2,2)]
    s = Swarm(coordinates, rm=Robotmodel(limit_circle_size=2))
    r1 = s.robots[0]
    r2 = s.robots[1]

    target = (1,3)

    pos = r1.limit_circle(r2, target)
    assert pos[0] == 1.
    assert pos[1] == 2.366025403784439


def test_limit_circle_all():
    pass


def test_get_debug_plot():
    class TestRobot(Robot):
        def look_compute(self):
            return self.position
    test_for = [TestRobot, ObvGathGrid, TriangleGridFormationRobot, GoToCenterRobot]
    coordinates = [(1, 1), (2, 2), (1,2)]
    for RC in test_for:
        s = Swarm(coordinates, RobotClass=RC)
        for level in range(10):
            for r in s.robots:
                args = r.get_debug_plot(level)
                if args is None:
                    a = 5
                plt.plot(*args)

