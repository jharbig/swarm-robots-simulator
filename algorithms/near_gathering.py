import numpy as np
from simulator import Robot, Robotmodel


class GoToCenterRobot(Robot):
    name = "Go-To-Center (Gathering)"
    target_ids = [1, 14, 12, 3, 15, 6, 11]
    target_id_iterations = {
        2: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19],
        4: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 8],
        6: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 14],
        8: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4],
        10: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5],
        11: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5],
        12: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5],
        13: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 5, 0, 2],
        14: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 5, 0, 2],
        15: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 5, 0, 2],
        16: [1, 14, 12, 3, 15, 6, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2],
        17: [1, 14, 12, 3, 15, 6, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2],
        19: [1, 14, 12, 3, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2],
        20: [1, 14, 12, 3, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2],
        21: [1, 14, 12, 3, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2],
        22: [1, 14, 12, 3, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2],
        23: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2],
        24: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2],
        25: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2],
        26: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2],
        28: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        30: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        32: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        34: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        36: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        38: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        40: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        42: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        43: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        44: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        45: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        46: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        47: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        48: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        49: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        50: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        51: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        52: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        53: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        54: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        55: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        56: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        57: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        58: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        59: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        60: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        61: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        62: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        63: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        64: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        65: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        66: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        67: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        68: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        69: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        70: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        71: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        72: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        73: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        74: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        75: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        76: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        77: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        78: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        79: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        80: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        81: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        82: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        83: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        84: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        85: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        86: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        87: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        88: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        89: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10],
        90: [1, 14, 12, 3, 15, 6, 11, 18, 13, 19, 7, 8, 9, 16, 14, 4, 17, 5, 0, 2, 10]

    }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.robot_model = self.get_default_robot_model()
        self.iteration = 0

    def look_compute(self):
        """Calculate the next position for the robot and its neighbors towards the swarm's centroid."""
        if self.iteration in self.target_id_iterations:
            target_ids = self.target_id_iterations[self.iteration]
            robots_to_move = self.get_target_group_with_neighbors(target_ids)

            if robots_to_move:
                centroid = self.calculate_swarm_centroid()
                for robot in robots_to_move:
                    movement_vector = self.calculate_movement_vector(centroid, robot.position, half_distance=True)
                    robot.position += movement_vector

        self.iteration += 1
        return self.position

    def get_target_group_with_neighbors(self, target_ids):
        """Return a set of all target robots and their neighbors to move together."""
        robots_to_move = set()

        def gather_neighbors(robot):
            if robot in robots_to_move:
                return
            robots_to_move.add(robot)

        for robot in self.swarm.robots:
            if robot.id in target_ids:
                gather_neighbors(robot)

        return robots_to_move

    def get_neighbors_within_viewing_range(self, robot=None):
        """Return a list of neighboring robots within the viewing range and with targeted IDs."""
        if robot is None:
            robot = self

        return [
            r for r in self.swarm.robots
            if np.linalg.norm(robot.position - r.position) <= robot.robot_model.viewing_range
        ]

    def calculate_swarm_centroid(self):
        """Calculate the centroid of all robots in the swarm."""
        all_positions = [robot.position for robot in self.swarm.robots]
        return np.mean(all_positions, axis=0)

    def calculate_movement_vector(self, centroid, position=None, half_distance=False):
        """Calculate the movement vector towards the centroid by an ϵ-fraction."""
        epsilon = 0.01
        if position is None:
            position = self.position

        movement_vector = epsilon * (centroid - position)

        if half_distance:
            movement_vector *= 0.5

        return movement_vector

    @staticmethod
    def get_default_robot_model():
        """Create and return the default robot model with updated properties."""
        rm = Robot.get_default_robot_model()
        update_rm = Robotmodel(viewing_range=0.4, limit_circle_size=1, join_multiple_robots=True)
        rm.__update__(update_rm)
        return rm

    def get_debug_plot(self, level):
        """Return the plot data for debugging, based on the specified level."""
        if level <= 1:
            return super(GoToCenterRobot, self).get_debug_plot(level)

        if level == 2:
            return self.chain_plot()

        return []

    def chain_plot(self):
        """Generate a detailed plot for debugging at level 2."""

        self.mid_point_global = []
        chain_plot = []

        if self.id not in self.target_ids:
            return []

        target_swarm = [robot for robot in self.swarm.robots if robot.id in self.target_ids]
        ordered_swarm = sorted(target_swarm, key=lambda r: self.target_ids.index(r.id))
        current_index = self.target_ids.index(self.id)
        left_neighbor = ordered_swarm[(current_index - 1) % len(ordered_swarm)]
        right_neighbor = ordered_swarm[(current_index + 1) % len(ordered_swarm)]

        for id in range(7):
            left_neighbor1 = ordered_swarm[(id - 1) % len(ordered_swarm)]
            right_neighbor1 = ordered_swarm[(id + 1) % len(ordered_swarm)]

            midpoint = self.calculate_midpoint(left_neighbor1.position, right_neighbor1.position)
            self.mid_point_global.append(midpoint)

        for idx, value in enumerate(self.mid_point_global):
            if idx == len(self.mid_point_global) - 1:
                chain_plot += self.get_plot_coordinates(self.mid_point_global[0], self.mid_point_global[idx]) + ["-y"]
            else:
                chain_plot += self.get_plot_coordinates(self.mid_point_global[idx], self.mid_point_global[idx+1]) + ["-y"]
        chain_plot += self.plot_chain_connections(left_neighbor, right_neighbor)

        return chain_plot

    def plot_chain_connections(self, left_neighbor, right_neighbor):
        """Plot connections within the chain of robots and store midpoints in mid_point_global."""
        chain_plot = []

        if left_neighbor is not None and right_neighbor is not None:
            mid_point = (left_neighbor.position + right_neighbor.position) / 2
            chain_plot += self.get_plot_coordinates(self.position, mid_point) + ["-r"]
            chain_plot += self.get_plot_coordinates(left_neighbor.position, right_neighbor.position) + ["--g"]
            chain_plot += [mid_point[0], mid_point[1], "oy"]

        if left_neighbor is not None:
            chain_plot += self.get_plot_coordinates(self.position, left_neighbor.position) + ["-b"]
        if right_neighbor is not None:
            chain_plot += self.get_plot_coordinates(self.position, right_neighbor.position) + ["-b"]

        return chain_plot

    def calculate_midpoint(self, pos1, pos2):
        """Calculate midpoint between two positions (2D or 3D)."""
        return (np.array(pos1) + np.array(pos2)) / 2.0
