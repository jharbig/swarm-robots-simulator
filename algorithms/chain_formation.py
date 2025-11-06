from simulator import Robot, Robotmodel, Swarm
import utility as util
import tkinter as tk
import numpy as np


class ChainFormationRobot(Robot):
    name = "Chain Formation"

    @staticmethod
    def get_default_robot_model():
        rm = Robot.get_default_robot_model()
        u_rm = Robotmodel(viewing_range=np.inf)
        rm.__update__(u_rm)
        return rm

    def look_compute(self):
        """

        Move the robot to maintain synchronous chain formation and calculate its position
        :return: position of the robot
        """
        # Get the left and right neighbors
        left_neighbor = self.get_left_neighbor()
        right_neighbor = self.get_right_neighbor()

        # Calculate the desired position based on the positions of the neighbors
        if left_neighbor is None and right_neighbor is None:
            # Single robot, stay in place
            desired_position = self.position
        elif left_neighbor is None or right_neighbor is None:
            # The first robot in the chain
            desired_position = self.position
        else:
            # Move to the midpoint between the two neighbors
            midpoint = (left_neighbor.position + right_neighbor.position) / 2
            diff_left = midpoint - left_neighbor.position
            diff_right = midpoint - right_neighbor.position
            desired_position = midpoint - diff_left - diff_right

        return desired_position

    def get_left_neighbor(self):
        """
        Find left nearest neighbor
        :return: nearest
        """
        neighbors = self.compute_neighborhood()
        nearest = None
        for n in neighbors:
            if n.position[0] > self.position[0] and (nearest is None or n.position[0] < nearest.position[0]):
                nearest = n
        return nearest

    def get_right_neighbor(self):
        """
        Find the right nearest neighbor
        :return: nearest
        """
        neighbors = self.compute_neighborhood()
        nearest = None
        for n in neighbors:
            if n.position[0] < self.position[0] and (nearest is None or n.position[0] > nearest.position[0]):
                nearest = n
        return nearest

    def chain_plot(self, depth=0, max_depth=10):
        if depth > max_depth:
            return []  # To prevent infinite recursion

        left_neighbor = self.get_left_neighbor()
        right_neighbor = self.get_right_neighbor()

        if left_neighbor is None and right_neighbor is None:
            # single robot, display its position only
            return self.get_plot_coordinates(self.position) + ["or"]

        chain_plot = []

        if left_neighbor is None:
            # the first robot in the chain, display a line to the right neighbor
            chain_plot += self.get_plot_coordinates(self.position, right_neighbor.position) + ["-b"]
            chain_plot += right_neighbor.chain_plot(depth + 1, max_depth)
            return chain_plot

        if right_neighbor is None:
            # the last robot in the chain, display a line to the left neighbor
            chain_plot += self.get_plot_coordinates(self.position, left_neighbor.position) + ["-b"]
            chain_plot += left_neighbor.chain_plot(depth + 1, max_depth)
            return chain_plot

        # display a line to both neighbors
        chain_plot += self.get_plot_coordinates(self.position, left_neighbor.position) + ["-b"]
        chain_plot += self.get_plot_coordinates(self.position, right_neighbor.position) + ["-b"]

        return chain_plot

    def next_pos(self):
        n_pos = self.look_compute()
        if n_pos is None:
            n_pos = self.position
        return self.get_plot_coordinates(self.position, n_pos) + ["-r"]

    def get_debug_plot(self, level):
        if level <= 1:
            return super(ChainFormationRobot, self).get_debug_plot(level)

        left_neighbor = self.get_left_neighbor()
        right_neighbor = self.get_right_neighbor()

        if left_neighbor is None and right_neighbor is None:
            # single robot, display its position only
            return self.get_plot_coordinates(self.position) + ["or"]

        if left_neighbor is None:
            # the first robot in the chain, display a line to the right neighbor
            chain_plot = self.get_plot_coordinates(self.position, right_neighbor.position) + ["-b"]
            #chain_plot += right_neighbor.get_debug_plot(1)
            return chain_plot

        if right_neighbor is None:
            # the last robot in the chain, display a line to the left neighbor
            chain_plot = self.get_plot_coordinates(self.position, left_neighbor.position) + ["-b"]
            #chain_plot += left_neighbor.get_debug_plot(1)
            return chain_plot

        # display a line to both neighbors
        chain_plot = self.get_plot_coordinates(self.position, left_neighbor.position) + ["-b"]
        chain_plot += self.get_plot_coordinates(self.position, right_neighbor.position) + ["-b"]
        #chain_plot += left_neighbor.get_debug_plot(1)
        #chain_plot += right_neighbor.get_debug_plot(1)

        if level > 2:
            # recursively display debug plot for left and right neighbors
            chain_plot += left_neighbor.get_debug_plot(level - 1)
            chain_plot += right_neighbor.get_debug_plot(level - 1)

        return chain_plot



