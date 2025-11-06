import numpy as np

from simulator.robot import Robot
from simulator.robotmodel import Robotmodel


class PatternRobot(Robot):
    pattern_dict = None
    negated_color_chars = []

    name = "Grid algorithm with explicit pattern"

    def get_default_robot_model():
        rm = Robot.get_default_robot_model()
        rm.__update__(Robotmodel(grid=True))
        return rm

    def __init__(self, *args, **kwargs):
        self.last_matched_rotation = None
        self.last_matched_target_point = None
        super(PatternRobot, self).__init__(*args, **kwargs)

    def match_color(self, color_char):
        """
        Checks, whether the color of a robot matches with the given color in the pattern (it is given by a char)
        :param color_char: char
        :return: bool
        """
        return True

    @classmethod
    def add_pattern(cls, name, pattern_str):
        if cls.pattern_dict is None:
            cls.pattern_dict = dict()
        cls.pattern_dict[name] = Pattern(pattern_str)

    def match_pattern(self, pattern_str, rotations=None, mirroring=True):
        pat = self.pattern_dict[pattern_str]
        if rotations is None:
            if mirroring:
                rotations = Pattern.rotations
            else:
                rotations = Pattern.rotations[0:4]
        for rot in rotations:
            if self.match_pattern_rotation(pat, rot):
                self.last_matched_rotation = rot
                self.last_matched_target_point = (
                    np.dot(rot, pat.target_point) + self.position
                )
                return True
        return False

    def match_pattern_rotation(self, pattern, rotation):
        for char, pos in pattern.pattern_list:
            pos = np.dot(rotation, pos) + self.position
            if not self.match_position(pos, char):
                return False
        return True

    def match_position(self, pos, char):
        r_on_pos = self.swarm.get_pos(pos)
        if char == "E":
            return len(r_on_pos) == 0
        found = False
        for r in r_on_pos:
            if r.match_color(char):
                found = True
                break
        if char in self.negated_color_chars:
            return not found
        return found


class Pattern:

    _rotation0 = np.array([[1, 0], [0, 1]])
    _rotation90 = np.array([[0, -1], [1, 0]])
    _rotation180 = np.dot(_rotation90, _rotation90)
    _rotation270 = np.dot(_rotation180, _rotation90)
    _mirror_horizontal = np.array([[1, 0], [0, -1]])
    rotations = [
        _rotation0,
        _rotation90,
        _rotation180,
        _rotation270,
        np.dot(_mirror_horizontal, _rotation0),
        np.dot(_mirror_horizontal, _rotation90),
        np.dot(_mirror_horizontal, _rotation180),
        np.dot(_mirror_horizontal, _rotation270),
    ]

    def __init__(self, pattern_str):
        self.pattern_list = []
        self.target_point = None
        y = 0
        origin = None
        for line in pattern_str.split("\n"):
            x = 0
            for char in line:
                if char.islower():
                    assert self.target_point is None
                    self.target_point = np.array([x, y])
                    char = char.upper()
                if char == "R":  # R: the origin
                    origin = np.array([x, y])
                elif char == "Z":  # Z: target point in empty cell
                    pass
                elif char != " ":
                    self.pattern_list.append([char, np.array([x, y])])
                x += 1
            y += 1
        assert origin is not None
        for item in self.pattern_list:
            item[1] -= origin
            item[1] *= (1, -1)
        if self.target_point is not None:
            self.target_point -= origin
            self.target_point *= (1, -1)
