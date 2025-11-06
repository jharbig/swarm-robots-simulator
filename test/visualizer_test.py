import pytest
from simulator.visualizer import Visualizer
from simulator import Swarm, Robot, Robotmodel
from algorithms import GoToAvgPosRobot, MoveNorthRobot
from matplotlib import pyplot

def test_init():
    with pytest.raises(TypeError):
        v = Visualizer(swarm = 1)
    with pytest.raises(ValueError):
        coordinates = [(1,1),(1,2)]
        s = Swarm(coordinates, GoToAvgPosRobot)
        v = Visualizer(s,-3)

def test_get_data_points():
    s = Swarm([(0,0), (1,1)], MoveNorthRobot)
    v = Visualizer(s)
    d = v.get_data_points(0)
    assert sorted(d["x"]) == [0,1]
    assert sorted(d["y"]) == [0,1]
    d = v.get_data_points(1)
    assert sorted(d["x"]) == [0, 1]
    assert sorted(d["y"]) == [1, 2]
    d = v.get_data_points(4)
    assert sorted(d["x"]) == [0, 1]
    assert sorted(d["y"]) == [4, 5]
    d = v.get_data_points(0)
    assert sorted(d["x"]) == [0, 1]
    assert sorted(d["y"]) == [0, 1]
    with pytest.raises(IndexError):
        d = v.get_data_points(-1)

def test_plot_colors_and_additional_datas():
    class TestRobot(MoveNorthRobot):
        def get_default_robot_model():
            rm = Robot.get_default_robot_model()
            rm.__update__(Robotmodel(luminous=True))
            return rm

        def get_algorithm_specific_global_plot(swarm):
            return Robot.get_plot_coordinates((0,0), (1,1), (3,10)) + ["-k"]

        def look_compute(self):
            pos = super(TestRobot, self).look_compute()
            return pos, self.light

    small_coordinates = [(1, 1), (2, 2), (3, 3), (1, 3), (2, 4), (3, 4), (3, 5), (3, 6)]
    small_colors = ["y", "y", "y", "y", "r", "r", "r", "r"]

    s = Swarm(robot_lights=small_colors, robot_coordinates=small_coordinates, RobotClass=TestRobot,
              abort_when_execution_finished=False)
    vis = Visualizer(swarm=s)
    for i in range(10):
        data = vis.get_data_points(i)
        #print(data)
        assert data["colors"] == small_colors
        assert len(data["global_plot"]) == 3
        args = vis.get_plot_args(i)
        #print(args)
        assert len(args[3]) == 1 and len(args[4]) == 1 and type(args[5]) is str
        pyplot.plot(*args)


def test_debug_plot():
    class TestRobot(MoveNorthRobot):
        def get_debug_plot(self, level):
            if level == 1:
                return [(1, 7), (1, 8), "-b"]
            if level == 2:
                return [(2, 7), (3, 8), "-y"]
            if level == 3:
                return [(self.id, 10), (self.id, 11), "-y"]
            return []

    small_coordinates = [(1, 1), (2, 2), (3, 3), (1, 3), (2, 4), (3, 4), (3, 5), (3, 6)]

    s = Swarm(robot_coordinates=small_coordinates, RobotClass=TestRobot,
              abort_when_execution_finished=False)
    # test no debug
    vis = Visualizer(swarm=s, debug_ids=None, debug_level=0)
    data = vis.get_data_points(0)
    assert data["debug_plot"] == []
    vis = Visualizer(swarm=s)
    data = vis.get_data_points(0)
    assert data["debug_plot"] == []

    # test debug ids
    vis = Visualizer(swarm=s, debug_ids=[4], debug_level=3)
    data = vis.get_data_points(0)
    assert data["debug_plot"] == [(4, 10), (4, 11), "-y"]
    vis = Visualizer(swarm=s, debug_ids=[4, 5], debug_level=3)
    data = vis.get_data_points(0)
    assert data["debug_plot"] == [(4, 10), (4, 11), "-y", (5, 10), (5, 11), "-y"]
    vis = Visualizer(swarm=s, debug_ids=None, debug_level=3)
    data = vis.get_data_points(0)
    debug_plot_assert = []
    for i in range(len(small_coordinates)):
        debug_plot_assert += [(i, 10), (i, 11), "-y"]
    assert data["debug_plot"] == debug_plot_assert

    # test debug level
    vis = Visualizer(swarm=s, debug_ids=[4], debug_level=1)
    data = vis.get_data_points(0)
    assert data["debug_plot"] == [(1, 7), (1, 8), "-b"]
    vis = Visualizer(swarm=s, debug_ids=[4], debug_level=2)
    data = vis.get_data_points(0)
    assert data["debug_plot"] == [(2, 7), (3, 8), "-y"]


