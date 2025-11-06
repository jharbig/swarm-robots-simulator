from simulator import Robot, Robotmodel, Swarm
import utility as util
import numpy as np
import random


class LineFormationRobot(Robot):
    name = "Line Formation"

    @staticmethod
    def get_default_robot_model():
        rm = Robot.get_default_robot_model()
        u_rm = Robotmodel(viewing_range=1, viewing_range_type="square")
        rm.__update__(u_rm)
        return rm

    def look_compute(self):
        if self.get_rightmost_neighbor() != self:
            return self.position
        leftmost = self.get_leftmost_neighbor()
        if leftmost == self:
            return self.line_algo()
        x = leftmost.position[0]
        nearest_above = self.get_nearest_neighbor_above()
        if nearest_above is None:
            nearest_above = self
        y = (nearest_above.position[1] + self.position[1] * 2) / 3
        return (x, y)

    def line_algo(self):
        return self.position

    def get_rightmost_neighbor(self):
        neighbors = self.compute_neighborhood()
        rightmost = self
        for n in neighbors:
            if n.position[0] > rightmost.position[0]:
                rightmost = n
        return rightmost

    def get_leftmost_neighbor(self):
        neighbors = self.compute_neighborhood()
        leftermost = self
        for n in neighbors:
            if n.position[0] < leftermost.position[0]:
                leftermost = n
        return leftermost

    def get_nearest_neighbor_above(self):
        neighbors = self.compute_neighborhood()
        nearest = None
        for n in neighbors:
            if n.position[1] > self.position[1] and (nearest is None or n.position[1] < nearest.position[1]):
                nearest = n
        return nearest

    def get_nearest_neighbor_below(self):
        neighbors = self.compute_neighborhood()
        nearest = None
        for n in neighbors:
            if n.position[1] < self.position[1] and (nearest is None or n.position[1] > nearest.position[1]):
                nearest = n
        return nearest

    def get_debug_plot(self, level):
        if level <= 1:
            return super(LineFormationRobot, self).get_debug_plot(level)
        return []


class MaxLineFormationRobot(LineFormationRobot):
    name = "Max Line Formation"

    def line_algo(self):
        nearest_above = self.get_nearest_neighbor_above()
        nearest_below = self.get_nearest_neighbor_below()
        if nearest_above is None:
            if nearest_below is None:
                return self.position
            y = (self.position[1] + self.rm.viewing_range + nearest_below.position[1]) / 2
        elif nearest_below is None:
            if nearest_above is None:
                return self.position
            y = (self.position[1] - self.rm.viewing_range + nearest_above.position[1]) / 2

        else:
            y = (nearest_above.position[1] + nearest_below.position[1]) / 2
        return (self.position[0], y)
