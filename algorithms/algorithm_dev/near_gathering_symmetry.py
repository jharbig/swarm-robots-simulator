import math

import numpy as np
from simulator import Robot, Robotmodel


class GoToCenterSymmetry(Robot):
    name = "Go-To-Center (Gathering Symmetry)"
    target_ids = [1, 14, 12, 3, 15, 6, 11]
    global_chain_plot = []
    state = 0

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.robot_model = self.get_default_robot_model()
        self.iteration = 0

    def look_compute(self):
        """Move the robot towards the halfway points in the chain and move robots between the targets and
        half-distance towards the midpoint. """
        robots_to_move = self.get_target_group_with_neighbors(self.target_ids)

        if robots_to_move:
            for robot in robots_to_move:
                robot_index = self.target_ids.index(robot.id)

                if robot_index < len(self.mid_point_global_half):
                    half_distance_position = self.mid_point_global_half[robot_index]

                    # Calculate movement vector towards the half-distance point
                    vector_to_half_distance = half_distance_position - robot.position
                    distance_to_half_distance = np.linalg.norm(vector_to_half_distance)

                    # Move target robots towards the half-distance point
                    if distance_to_half_distance > 1e-3:
                        movement_towards_half_distance = (vector_to_half_distance / distance_to_half_distance) * 0.01
                        robot.position += movement_towards_half_distance
                    else:
                        if np.linalg.norm(robot.position - half_distance_position) < 1e-3:
                            self.state = 0
                            GoToCenterSymmetry.global_chain_plot = []

                    # Move robots between the target and half-distance positions
                    robots_in_between = self.find_robots_between_targets_and_half_distance()
                    for robot in robots_in_between:
                        for idx, target_robot_id in enumerate(self.target_ids):
                            half_distance_position = self.mid_point_global_half[idx]
                            vector_to_half_distance = half_distance_position - robot.position
                            distance_to_half_distance = np.linalg.norm(vector_to_half_distance)

                            if distance_to_half_distance > 1e-3:
                                movement_towards_midpoint = (vector_to_half_distance / distance_to_half_distance) * 0.01
                                robot.position += movement_towards_midpoint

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
            return super(GoToCenterSymmetry, self).get_debug_plot(level)

        if level == 2:
            if self.state == 0:
                self.global_chain_plot = self.chain_plot()
                self.state += 1
            return self.global_chain_plot

        return []

    def chain_plot(self):
        """Generate a detailed plot for debugging at level 2."""

        self.mid_point_global = []
        self.mid_point_global_half = []
        self.mid_point_global1 = []
        self.mid_point_global_half1 = []
        chain_plot = []

        if self.id not in self.target_ids:
            return []

        target_swarm = [robot for robot in self.swarm.robots if robot.id in self.target_ids]
        ordered_swarm = sorted(target_swarm, key=lambda r: self.target_ids.index(r.id))
        current_index = self.target_ids.index(self.id)

        left_neighbor = ordered_swarm[(current_index - 1) % len(ordered_swarm)]
        right_neighbor = ordered_swarm[(current_index + 1) % len(ordered_swarm)]

        for id in range(len(ordered_swarm)):
            left_neighbor1 = ordered_swarm[(id - 1) % len(ordered_swarm)]
            right_neighbor1 = ordered_swarm[(id + 1) % len(ordered_swarm)]

            midpoint = self.calculate_midpoint(left_neighbor1.position, right_neighbor1.position)
            self.mid_point_global.append(midpoint)

        for id in range(len(ordered_swarm)):
            half_distance_position = self.calculate_half_distance_position(ordered_swarm[id].position,
                                                                           self.mid_point_global[id])
            chain_plot += self.get_plot_coordinates(ordered_swarm[id].position, half_distance_position) + ["-r"]
            self.mid_point_global_half.append(half_distance_position)

        for id in range(len(self.mid_point_global_half)):
            left_neighbor2 = self.mid_point_global_half[(id - 1) % len(self.mid_point_global_half)]
            right_neighbor2 = self.mid_point_global_half[(id + 1) % len(self.mid_point_global_half)]

            midpoint1 = self.calculate_midpoint(left_neighbor2, right_neighbor2)
            self.mid_point_global1.append(midpoint1)

        for id in range(len(self.mid_point_global_half)):
            half_distance_position1 = self.calculate_half_distance_position(self.mid_point_global_half[id],
                                                                            self.mid_point_global1[id])
            chain_plot += self.get_plot_coordinates(self.mid_point_global_half[id], half_distance_position1) + ["-r"]
            self.mid_point_global_half1.append(half_distance_position1)

        for idx in range(len(self.mid_point_global)):
            next_idx = (idx + 1) % len(self.mid_point_global)
            chain_plot += self.get_plot_coordinates(self.mid_point_global_half1[idx],
                                                    self.mid_point_global_half1[next_idx]) + ["-y"]
            chain_plot += self.get_plot_coordinates(self.mid_point_global_half[idx],
                                                    self.mid_point_global_half[next_idx]) + ["--r"]
        chain_plot += self.plot_chain_connections(left_neighbor, right_neighbor)

        return chain_plot

    def plot_chain_connections(self, left_neighbor, right_neighbor):
        """Plot connections within the chain of robots and store midpoints in mid_point_global."""
        chain_plot = []

        if left_neighbor is not None:
            chain_plot += self.get_plot_coordinates(self.position, left_neighbor.position) + ["-b"]
        if right_neighbor is not None:
            chain_plot += self.get_plot_coordinates(self.position, right_neighbor.position) + ["-b"]

        return chain_plot

    def calculate_midpoint(self, pos1, pos2):
        """Calculate midpoint between two positions (2D or 3D)."""
        return (np.array(pos1) + np.array(pos2)) / 2.0

    def calculate_distance(self, pos1, pos2):
        """Calculate the Euclidean distance between two positions."""
        return math.sqrt((pos2[0] - pos1[0]) ** 2 + (pos2[1] - pos1[1]) ** 2)

    def calculate_half_distance_position(self, pos1, midpoint):
        """Calculate the position that is halfway between pos1 and the midpoint."""
        vector_to_midpoint = np.array(midpoint) - np.array(pos1)
        half_distance_position = np.array(pos1) + 0.5 * vector_to_midpoint
        return half_distance_position

    def find_robots_between_targets_and_half_distance(self):
        """
        Determine the robots present between the target IDs and their corresponding half-distance positions.
        Returns a list of robots that are between the target positions and their calculated half-distance positions.
        """
        robots_in_between = []
        if len(self.mid_point_global_half) < len(self.target_ids):
            return robots_in_between
        for robot in self.swarm.robots:
            if robot.id in self.target_ids:
                continue
            for idx, target_robot_id in enumerate(self.target_ids):
                target_robot = next(r for r in self.swarm.robots if r.id == target_robot_id)
                half_distance_position = self.mid_point_global_half[idx]
                vector_target_to_half_distance = np.array(half_distance_position) - np.array(target_robot.position)
                vector_target_to_robot = np.array(robot.position) - np.array(target_robot.position)
                total_distance_to_half = np.linalg.norm(vector_target_to_half_distance)
                projection_length = np.dot(vector_target_to_robot, vector_target_to_half_distance) / np.linalg.norm(
                    vector_target_to_half_distance)
                if 0 < projection_length < total_distance_to_half:
                    robots_in_between.append(robot)
                    break

        return robots_in_between
