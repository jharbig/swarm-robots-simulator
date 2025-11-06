from simulator import Swarm, Robotmodel, Robot
import utility as util
from algorithms import GoToAvgPosRobot
import pytest
import numpy as np


def test_init():
    class SomeRobot:
        def __init__(self):
            self.a = 0
    coordinates = [(1,1), (2,2), (3,3)]
    with pytest.raises(TypeError):
        s = Swarm(coordinates, SomeRobot)


def test_light():
    class SomeRobot(Robot):
        def look_compute(self):
            return (0,0), "light_final"
    assert SomeRobot.get_default_robot_model().dimensions == 2
    rm = Robotmodel(luminous=True, initial_light="init_test")
    coordinates = [(0,0), (0,0)]
    lights = ["light1", "light2"]
    s1 = Swarm(RobotClass=SomeRobot, rm=rm, robot_coordinates=coordinates, robot_lights=lights)
    assert s1.robots[0].light == "light1" and s1.robots[1].light == "light2"
    s1.run_step()
    assert s1.robots[0].light == s1.robots[1].light == "light_final"
    s2 = Swarm(robot_coordinates=coordinates, rm=rm)
    assert s2.robots[0].light == s2.robots[1].light == "init_test"
    with pytest.raises(ValueError):
        s3 = Swarm(rm=rm, robot_coordinates=coordinates, robot_lights=["light"])
    rm = Robotmodel(luminous=False)
    s4 = Swarm(rm=rm, robot_coordinates=coordinates)
    with pytest.raises(AttributeError):
        _ = s4.robots[0].light

def test_get_robots_in_rectangle():
    s = Swarm([(0,0), (0.5, 0.5), (1,1)])
    assert len(s.get_robots_in_rectangle((0,0), (1,1))) == 3
    assert len(s.get_robots_in_rectangle((0.1, 0.1), (1, 1))) == 2
    assert len(s.get_robots_in_rectangle((0.5, 0.5), (0.5, 0.5))) == 1


def test_neighborhood_computation():
    coordinates = util.SwarmCoordinates.rectangle_swarm_empty_middle(6,6)
    s = Swarm(coordinates, RobotClass=GoToAvgPosRobot, rm=Robotmodel(viewing_range=1.5))
    s2 = Swarm(coordinates, RobotClass=GoToAvgPosRobot, rm=Robotmodel(viewing_range=1.5), optimize=False)
    a = util.robot_ids(s.compute_neighborhood(s.robots[0]))
    b =  util.robot_ids(s2.compute_neighborhood(s2.robots[0]))
    a.sort()
    b.sort()
    assert a == b

    s.run_step()
    s2.run_step()
    a = util.robot_ids(s2.compute_neighborhood(s2.robots[0]))
    b = util.robot_ids(s2.compute_neighborhood(s2.robots[0]))
    a.sort()
    b.sort()
    assert a == b

    s.run_step()
    s2.run_step()
    a = util.robot_ids(s2.compute_neighborhood(s2.robots[0]))
    b = util.robot_ids(s2.compute_neighborhood(s2.robots[0]))
    a.sort()
    b.sort()
    assert a == b

    s = Swarm(coordinates, RobotClass=GoToAvgPosRobot, rm=Robotmodel(viewing_range=np.infty))
    neig = s.compute_neighborhood(s.robots[0])
    assert len(neig) == len(coordinates)


def test_get_pos():
    coordinates = util.SwarmCoordinates.rectangle_swarm_empty_middle(100,100)
    s = Swarm(coordinates, RobotClass=GoToAvgPosRobot, rm=Robotmodel(viewing_range=1.5))
    s.run_step()
    s.run_step()
    s.run_step()

    for r in s.robots:
        pos = r.position
        assert s.get_pos(pos) == s.get_robots_in_rectangle(pos,pos)


def test_abort_when_finished():
    coordinates = util.SwarmCoordinates.random_swarm_not_connected(5,5,10)
    s = Swarm(coordinates, RobotClass=Robot, abort_when_execution_finished=True)
    s.run_step()
    assert s.final_state
    s = Swarm(coordinates, RobotClass=Robot, abort_when_execution_finished=False)
    for _ in range(10):
        s.run_step()
        assert not s.final_state
    s = Swarm(coordinates, RobotClass=Robot, abort_when_execution_finished=False, max_iterations=5)
    for _ in range(100):
        s.run_step()
        if s.final_state:
            break
    assert s.timestep == 6
    assert s.final_timestep == 5


