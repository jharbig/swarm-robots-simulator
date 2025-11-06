from simulator import Robot, Robotmodel, Swarm
import utility as util
import numpy as np
import random


class UniformCircleFormationRobot(Robot):
    name = "Circle Formation"

    @staticmethod
    def get_default_robot_model():
        rm = Robot.get_default_robot_model()
        u_rm = Robotmodel(viewing_range=np.inf)
        rm.__update__(u_rm)
        return rm

    def look_compute(self):
        """
        Move the robot to maintain a uniform circular formation and calculate its position gradually
        :return: position of the robot
        """
        current_position = self.position
        desired_angle = self.compute_desired_angle()
        global_sec = self.get_global_sec()
        center = global_sec.center
        radius = global_sec.radius

        desired_position = center + np.array([radius * np.cos(desired_angle), radius * np.sin(desired_angle)])

        # Compute the next position as an interpolation between the current and desired positions
        next_position = current_position + 0.1 * (desired_position - current_position)

        return next_position

    def compute_desired_angle(self):
        """
        Compute the desired angle for the robot based on its position relative to other robots
        :return: desired angle in radians
        """
        global_sec = self.get_global_sec()
        center = global_sec.center

        # Compute angles of all robots including self w.r.t center
        angles = [self.angle_from_center(n.position, center) for n in self.compute_neighborhood()]

        # Sort the angles
        sorted_angles = sorted(angles)

        # Compute the desired angle based on the order of the robot in the sorted angles
        total_robots = len(sorted_angles)
        angle_increment = 2 * np.pi / total_robots

        # Get the index of this robot's angle
        my_angle = self.angle_from_center(self.position, center)
        my_index = sorted_angles.index(my_angle)

        return my_index * angle_increment

    def angle_from_center(self, position, center):
        """
        Compute the angle of a position with respect to a center.
        :param position: The position of the robot or point.
        :param center: The center point to compute the angle with respect to.
        :return: angle in [0, 2π]
        """
        relative_pos = position - center
        angle = np.arctan2(relative_pos[1], relative_pos[0])
        if angle < 0:  # Adjust to make sure angles are in [0, 2π]
            angle += 2 * np.pi
        return angle

    def get_global_sec(self):
        """
         Find the global sec of robots
        :return: global_sec
        """
        s = self.swarm
        if s.optimize:
            if "SEC-timestep" not in s.shared_information_for_robots \
                    or s.shared_information_for_robots["SEC-timestep"] != s.timestep:
                s.shared_information_for_robots["SEC-timestep"] = s.timestep
                robots_pos = util.robot_positions(self.compute_neighborhood())
                global_sec = util.smallest_enclosing_circle(robots_pos)
                s.shared_information_for_robots["SEC"] = global_sec
            else:
                global_sec = s.shared_information_for_robots["SEC"]
        else:
            robots_pos = util.robot_positions(self.compute_neighborhood())
            global_sec = util.smallest_enclosing_circle(robots_pos)
        return global_sec

    def get_projected_position_on_global_sec(self):
        """
        move the robot to it's global sec
        :return:
        """
        global_sec = self.get_global_sec()
        center = global_sec.center
        pos_from_center = self.position - center
        if all(self.position == center):
            pos_from_center = np.array((random.random() * 0.0001, random.random() * 0.0001))
        pos_from_center_norm = pos_from_center / np.linalg.norm(pos_from_center)
        return center + pos_from_center_norm * global_sec.radius

    def get_debug_plot(self, level):
        if level <= 1:
            return super(UniformCircleFormationRobot, self).get_debug_plot(level)
        sec = self.get_global_sec()
        sec_plot = self.get_circle_plot(sec.radius, sec.center) + ["-y"] + self.get_plot_coordinates(sec.center) + ["oy"]
        if level == 2:
            return sec_plot
        move_plot = super(UniformCircleFormationRobot, self).get_debug_plot(1)
        if level == 3:
            return sec_plot + move_plot
        proj_pos_plot = self.get_plot_coordinates(self.get_projected_position_on_global_sec(), self.position) + ["-g"]
        if level == 4:
            return sec_plot + proj_pos_plot
        if level == 5:
            return sec_plot + proj_pos_plot + move_plot
        return []
