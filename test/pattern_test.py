from simulator.pattern_robot import Pattern
from simulator import Swarm, PatternRobot
import numpy as np

def test_pattern_init():
    test_patter_str = """
            EEA
            ARb
            CDE
            """
    test_pattern = Pattern(test_patter_str)
    assert all(test_pattern.target_point == [1,0])
    assert len(test_pattern.pattern_list) == 8
    tmp_str = ""
    for pl in test_pattern.pattern_list:
        tmp_str += pl[0]
    assert tmp_str == "EEAABCDE"
    assert all(test_pattern.pattern_list[2][1] == [1,1])

    pat_inhibit_1 = """
               EX
              EXX
            EEXX
            RXX
            """
    pat = Pattern(pat_inhibit_1)
    assert pat.target_point is None

def test_add_patter():
    test_patter_str = """
                EEA
                ARb
                CDE
                """

    class TRobot(PatternRobot):
        pass
    assert TRobot.pattern_dict is None
    TRobot.add_pattern("test", test_patter_str)
    assert type(TRobot.pattern_dict["test"]) is Pattern
    assert PatternRobot.pattern_dict is None  # subclasses should not share the variable


def test_match_pattern():
    test_patter_str = """
                      X
                    REe
                    """
    matching_positions = [(2,1), (-1,2), (-2,-1), (1,-2), (2,-1), (-1,-2), (-2,1), (1,2)]
    target_points = [(2,0), (0,2), (-2,0), (0,-2), (2,0), (0,-2), (-2,0), (0,2)]

    class TRobot(PatternRobot):
        pass
    TRobot.add_pattern("test", test_patter_str)
    #print(TRobot.pattern_dict["test"].pattern_list)
    s = Swarm([(0,0), (0,0), (0,0)], TRobot, optimize=False)
    for i in range(8):
        s.robots[1].position = matching_positions[i]
        r = s.robots[0]
        assert type(r) is TRobot
        assert r.match_pattern("test")
        assert all(r.last_matched_target_point == target_points[i])
        #print(i, "\n", r.last_matched_rotation, "\n", Pattern.rotations[i])
        assert np.array_equal(Pattern.rotations[i], r.last_matched_rotation)

    not_matching = [(0,0), (0,1), (1,0), (2,2)]
    for p in not_matching:
        s.robots[1].position = p
        r = s.robots[0]
        assert type(r) is TRobot
        assert not r.match_pattern("test")

    s.robots[2].position = (1,0)
    s.robots[1].position = (2,1)
    assert not r.match_pattern("test")
    s.robots[1].position = (-2,-1)
    assert r.match_pattern("test")

    s.robots[0].position = (5,5)
    s.robots[1].position = (7,6)
    assert s.robots[0].match_pattern("test")
    assert all(s.robots[0].last_matched_target_point == (7,5))


