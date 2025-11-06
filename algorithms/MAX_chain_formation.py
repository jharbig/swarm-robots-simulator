from simulator import Robot, Robotmodel, Swarm
import utility as util
import numpy as np


class MAXChainFormationRobot(Robot):
    name = "MAX Chain Formation"

    @staticmethod
    def get_default_robot_model():
        rm = Robot.get_default_robot_model()
        u_rm = Robotmodel(viewing_range=np.inf)
        rm.__update__(u_rm)
        return rm

    def look_compute(self):
        """
        Move the robot to maintain Max-GtM chain formation and calculate its position
        :return: position of the robot
        """
        # Get the left and right neighbors
        left_neighbor = self.get_left_neighbor()
        right_neighbor = self.get_right_neighbor()

        # Calculate the desired position based on the positions of the neighbors
        if left_neighbor is None and right_neighbor is None:
            # Single robot, stay in place
            desired_position = self.position
        elif left_neighbor is None:
            # The first robot in the chain, move to the right of the right neighbor
            w = (right_neighbor.position - self.position) / np.linalg.norm(right_neighbor.position - self.position)
            virtual_robot_position = self.position - w
            desired_position = (virtual_robot_position + right_neighbor.position) / 2
        elif right_neighbor is None:
            # The last robot in the chain, move to the left of the left neighbor
            w = (left_neighbor.position - self.position) / np.linalg.norm(left_neighbor.position - self.position)
            virtual_robot_position = self.position - w
            desired_position = (left_neighbor.position + virtual_robot_position) / 2
        else:
            # Inner robot, move to the midpoint between the neighbors
            midpoint = (left_neighbor.position + right_neighbor.position) / 2
            desired_position = midpoint

        return desired_position

    def get_left_neighbor(self):
        """
        Find left nearest neighbor
        :return: nearest
        """
        neighbors = self.compute_neighborhood()
        nearest = None
        for n in neighbors:
            if n.position[0] < self.position[0] and (nearest is None or n.position[0] > nearest.position[0]):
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
            if n.position[0] > self.position[0] and (nearest is None or n.position[0] < nearest.position[0]):
                nearest = n
        return nearest

    def get_debug_plot(self, level):
        if level <= 1:
            return super(MAXChainFormationRobot, self).get_debug_plot(level)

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
