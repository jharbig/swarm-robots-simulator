from simulator import Robot, Robotmodel
import utility as util

class GoToCenterRobot(Robot):
    name = "Go-To-Center (Gathering)"
    def look_compute(self):
        center = self.get_smallest_enclosing_circle().center
        return self.all_limit_circles(center)

    @staticmethod
    def get_default_robot_model():
        rm = Robot.get_default_robot_model()
        update_rm = Robotmodel(viewing_range=1, limit_circle_size=1, join_multiple_robots=True)
        rm.__update__(update_rm)
        return rm

    def get_debug_plot(self, level):
        if level <= 1:
            return super(GoToCenterRobot, self).get_debug_plot(level)

        minimal_circle = self.get_smallest_enclosing_circle()
        circle_plot = self.get_circle_plot(minimal_circle.radius, minimal_circle.center) + ["-y"] +\
                     self.get_plot_coordinates(minimal_circle.center) + ["oy"] + \
                     self.get_plot_coordinates(self.position, minimal_circle.center) + ["-y"]
        viewing_range_plot = self.get_circle_plot(self.rm.viewing_range, self.position) + ["-r"]
        if level == 2:
            return circle_plot
        if level == 3:
            return circle_plot + viewing_range_plot
        return []

    def get_smallest_enclosing_circle(self):
        neighborhood = self.compute_neighborhood()
        points = util.robot_positions(neighborhood)
        #tuple_points = []
        #for p in points:
        #    tuple_points.append(tuple(p))
        #tuple_points = list(set(tuple_points))
        #print(len(points), len(tuple_points))
        minimal_circle = util.smallest_enclosing_circle(points)
        return minimal_circle
