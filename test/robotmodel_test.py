from simulator import Robotmodel, Robot, Swarm
import pytest
import numpy as np


def test_init_dimensions():

    with pytest.raises(TypeError):
        rm = Robotmodel(dimensions=1.5)

    with pytest.raises(ValueError):
        assert 3000000 not in Robotmodel._supported_dimensions
        rm = Robotmodel(dimensions=3000000)

    assert 2 in Robotmodel._supported_dimensions
    for d in Robotmodel._supported_dimensions:
        rm = Robotmodel(dimensions=d)
        assert rm.dimensions == d


def test_vr_vector():
    rm = Robotmodel.get_default_robot_model()
    assert rm.viewing_range == 3
    assert rm.dimensions == 2
    assert all(rm._vr_vector == (3, 3))
    rm.viewing_range = 4
    assert rm.viewing_range == 4
    assert all(rm._vr_vector == (4, 4))


def test_init_viewing_range():
    rm = Robotmodel(viewing_range=1337)
    assert rm.viewing_range == 1337
    with pytest.raises(TypeError):
        rm = Robotmodel(viewing_range=False)

    with pytest.raises(ValueError):
        rm = Robotmodel(viewing_range=-2)

    rm = Robotmodel(viewing_range=np.infty)
    assert rm.viewing_range == np.infty


def test_init_viewing_type():
    for vr_type in Robotmodel._supported_viewing_types:
        rm = Robotmodel(viewing_range_type=vr_type)
        assert rm.viewing_range_type == vr_type

    with pytest.raises(ValueError):
        assert "this-is-not-a-vr-type" not in Robotmodel._supported_viewing_types
        rm = Robotmodel(viewing_range_type="this-is-not-a-vr-type")

def test_init_time_model():
    for time_m in Robotmodel._supported_time_models:
        rm = Robotmodel(time_model=time_m)
        assert rm.time_model == time_m

    with pytest.raises(ValueError):
        assert "this-is-not-a-time-m" not in Robotmodel._supported_time_models
        rm = Robotmodel(time_model="this-is-not-a-time-m")


def test_init_limit_circle_size():
    rm = Robotmodel(limit_circle_size=1337)
    assert rm.limit_circle_size == 1337
    with pytest.raises(TypeError):
        rm = Robotmodel(limit_circle_size=False)

    with pytest.raises(ValueError):
        rm = Robotmodel(limit_circle_size=-2)


def test_init_bool_vars():
    bool_vars = ["grid", "luminous", "debug"]
    for bool_var in bool_vars:
        d = {bool_var: True}
        rm = Robotmodel(**d)
        assert rm.__getattribute__(bool_var)
        d = {bool_var: False}
        rm = Robotmodel(**d)
        assert not rm.__getattribute__(bool_var)
        with pytest.raises(TypeError):
            d = {bool_var: 2}
            rm = Robotmodel(**d)


def test_copy():
    rm = Robotmodel.get_default_robot_model()
    rm2 = rm.__copy__()
    assert isinstance(rm2, Robotmodel)
    rm2.viewing_range = 123123
    assert rm.viewing_range != 123132


def test__update__():
    rm = Robotmodel()
    assert rm.robot_model_is_used_only_for_update
    for attr in rm.get_relevant_attributes():
        if attr == "robot_model_is_used_only_for_update":
            continue
        assert rm.__getattribute__(attr) is None
    for attr in rm.get_relevant_attributes():
        if attr == "robot_model_is_used_only_for_update":
            continue
        rm2 = Robotmodel.get_default_robot_model()
        assert not rm2.robot_model_is_used_only_for_update
        #print(attr, rm.get_relevant_attributes())
        with pytest.raises(ValueError):
            rm2.__setattr__(attr, None)

    with pytest.raises(AttributeError):
        rm.robot_model_is_used_only_for_update = "True"

    rm = Robotmodel(viewing_range=123123)
    rm2 = Robotmodel.get_default_robot_model()
    rm2.__update__(rm)
    assert rm2.viewing_range == 123123
    assert rm2.luminous is not None

    class TestRobot(Robot):
        def get_default_robot_model():
            return Robotmodel()
    with pytest.raises(AttributeError):
        Swarm(RobotClass=TestRobot)
    s = Swarm(RobotClass=Robot)
    assert isinstance(s.rm, Robotmodel)
    assert not s.rm.robot_model_is_used_only_for_update
    with pytest.raises(TypeError):
        rm = Robotmodel(robot_model_is_used_only_for_update=2)


def test_get_relevant_attributes():
    rm = Robotmodel()
    assert "viewing_range" in rm.get_relevant_attributes()
    assert "_viewing_range" not in rm.get_relevant_attributes()
    assert "_viewing_range" in rm.__dir__()
    assert "__update__" not in rm.get_relevant_attributes()
    assert "__update__" in rm.__dir__()
    assert "get_default_robot_model" not in rm.get_relevant_attributes()
    assert "get_default_robot_model" in rm.__dir__()


def test_init_additional_kwargs_variables():
    rm = Robotmodel(this_var_does_not_exist=147)
    assert rm.this_var_does_not_exist == 147

def test_get_default_robot_model():
    rm = Robotmodel.get_default_robot_model()
    assert not rm.robot_model_is_used_only_for_update
    for attr in rm.get_relevant_attributes():
        assert rm.__getattribute__(attr) is not None
