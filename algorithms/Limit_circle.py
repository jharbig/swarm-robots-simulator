from simulator import Robot, Robotmodel, Swarm
import utility as util
import math
import numpy as np


class LimitCircleFormationRobot(Robot):
    name = "Limit Circle Formation"

    @staticmethod
    def get_default_robot_model():
        rm = Robot.get_default_robot_model()
        u_rm = Robotmodel(viewing_range=1, limit_circle_size=1, join_multiple_robots=True)
        rm.__update__(u_rm)
        return rm

    def look_compute(self):
        """
        Move the robot to its target point within the limit circle formation
        :return: target point
        """
        target_point = self.compute_target_point()
        return target_point

    def compute_target_point(self):
        """
        Compute the target point within the limit circle formation
        :return: target point
        """
        visible_robots = self.get_visible_robots()
        smallest_enclosing_circle = self.compute_smallest_enclosing_circle(visible_robots)
        center = smallest_enclosing_circle.center
        limit_circle_radius = 0.5
        limit_circle_center = self.calculate_limit_circle_center(center)
        # Create a line segment between the robot's position and the center of the smallest enclosing circle
        segment = [self.position, center]

        # Find all points within the limit circle that are not in the line segment
        points_in_limit_circle = self.find_points_in_limit_circle(visible_robots, limit_circle_center,
                                                                  limit_circle_radius, segment)
        # Find the point in the set of points that minimizes the distance to the center
        target_point = self.find_closest_point(points_in_limit_circle, center)

        return target_point

    def get_visible_robots(self):
        """
        Get all visible robots including self
        :return: list of visible robots
        """
        visible_robots = [self] + self.compute_neighborhood()
        return visible_robots

    def compute_smallest_enclosing_circle(self, robots):
        """
        Compute the smallest enclosing circle of a list of robots
        :param robots: list of robots
        :return: smallest enclosing circle
        """
        positions = [robot.position for robot in robots]
        smallest_enclosing_circle = util.smallest_enclosing_circle(positions)
        return smallest_enclosing_circle

    def calculate_limit_circle_center(self, center):
        """
        Calculate the center of the limit circle
        :param center: center of the smallest enclosing circle
        :return: center of the limit circle
        """
        midpoint = [(self.position[0] + center[0]) / 2, (self.position[1] + center[1]) / 2]
        return midpoint

    def find_points_in_limit_circle(self, robots, center, radius, segment):
        """
        Find all points within the limit circle that are not in the line segment
        :param robots: list of robots
        :param center: center of the limit circle
        :param radius: radius of the limit circle
        :param segment: line segment
        :return: set of points within the limit circle that are not in the line segment
        """
        points_in_limit_circle = set()
        for robot in robots:
            position = np.array(robot.position)
            if self.is_point_in_limit_circle(position, center, radius) and not self.is_point_on_segment(position,
                                                                                                        segment):
                points_in_limit_circle.add(tuple(position))
        return points_in_limit_circle

    def is_point_in_limit_circle(self, point, center, radius):
        """
        Check if a point is within the limit circle
        :param point: point to check
        :param center: center of the limit circle
        :param radius: radius of the limit circle
        :return: True if the point is within the limit circle, False otherwise
        """
        distance = math.sqrt((point[0] - center[0]) ** 2 + (point[1] - center[1]) ** 2)
        return distance <= radius

    def is_point_on_segment(self, point, segment):
        """
        Check if a point is on a line segment
        :param point: point to check
        :param segment: line segment
        :return: True if the point is on the segment, False otherwise
        """
        segment_start = segment[0]
        segment_end = segment[1]

        # Calculate the distances from the point to the segment's endpoints
        distance_start = math.sqrt((point[0] - segment_start[0]) ** 2 + (point[1] - segment_start[1]) ** 2)
        distance_end = math.sqrt((point[0] - segment_end[0]) ** 2 + (point[1] - segment_end[1]) ** 2)

        # Calculate the length of the segment
        segment_length = math.sqrt((segment_start[0] - segment_end[0]) ** 2 + (segment_start[1] - segment_end[1]) ** 2)

        # Check if the sum of the distances is equal to the segment length
        return math.isclose(distance_start + distance_end, segment_length)

    def find_closest_point(self, points, target):
        """
        Find the point in a set of points that minimizes the distance to a target point
        :param points: set of points
        :param target: target point
        :return: point that minimizes the distance to the target point
        """
        if not points:
            # Handle the case when there are no points in the set
            return target  # Return the target point or another default value

        closest_point = min(points, key=lambda p: math.sqrt((p[0] - target[0]) ** 2 + (p[1] - target[1]) ** 2))
        return closest_point

    def get_debug_plot(self, level):
        if level <= 1:
            return super(LimitCircleFormationRobot, self).get_debug_plot(level)

        limit_circle_center, limit_circle_radius = self.get_limit_circle()
        circle_plot = self.get_circle_plot(limit_circle_radius, limit_circle_center) + ["-g"]
        viewing_range_plot = self.get_circle_plot(self.rm.viewing_range, self.position) + ["-r"]
        if level == 2:
            return circle_plot
        if level == 3:
            return circle_plot + viewing_range_plot
        return []

    def get_limit_circle(self):
        visible_robots = self.get_visible_robots()
        smallest_enclosing_circle = self.compute_smallest_enclosing_circle(visible_robots)
        center = smallest_enclosing_circle.center
        limit_circle_radius = 0.5
        limit_circle_center = self.calculate_limit_circle_center(center)
        return limit_circle_center, limit_circle_radius

