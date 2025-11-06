from simulator import Robot, Robotmodel
import numpy as np
import random as rand
import math
import utility as util


class TriangleGridFormationRobot(Robot):
    name = "Diamond Grid Formation"

    @staticmethod
    def get_default_robot_model():
        rm = Robotmodel.get_default_robot_model()
        rm2 = Robotmodel(viewing_range=2)
        rm.__update__(rm2)
        return rm

    @staticmethod
    def check_execution_finished(
        previous_positions, current_positions, previous_lights=None, current_lights=None
    ):
        return util.AbortCondition.abort_when_summed_movement_smaller_threshold(previous_positions, current_positions, 1)


    def look_compute(self):
        ort_proj_cent, centroid = self.get_orthogonal_projected_point_on_opposite_triangle_side_and_centroid()
        if ort_proj_cent is None:
            return self.position
        ort_to_cent = centroid - ort_proj_cent
        norm = np.linalg.norm(ort_to_cent)
        if norm == 0:  # triangle is a line
            return self.position + (rand.random() * 0.0001, rand.random() * 0.0001)
        ort_to_cent_norm = ort_to_cent/norm  # normed orthogonal to centroid
        return centroid + ort_to_cent_norm / math.sqrt(3)
        #return centroid + ort_to_cent

    def get_nearest_neighbor(self):
        neighbors = self.compute_neighborhood()
        if self not in neighbors:
            return None
        neighbors.remove(self)
        if len(neighbors) > 0:
            min_n = min(neighbors, key=lambda x: self.distance(x))
            return min_n
        return None

    def get_second_triangle_robot(self, nearest_n):
        neighbors = self.compute_neighborhood()
        neighbors.remove(self)
        neighbors.remove(nearest_n)
        if len(neighbors) > 0:
            min_n = min(neighbors, key=lambda x: self.distance(x) + nearest_n.distance(x))
            return min_n
        return None

    def get_triangle_robots(self):
        r1 = self.get_nearest_neighbor()
        if r1 is None:
            return None, None
        r2 = self.get_second_triangle_robot(r1)
        #self._current_triangle_robots = (r1, r2)
        return r1, r2

    @staticmethod
    def get_centroid(*args):
        pos = list()
        if len(args) < 1:
            return ValueError("At least one robot must be given")
        for r in args:
            if not isinstance(r, Robot):
                raise TypeError("The parameters of get_centroid must by of type Robot")
            pos.append(r.position)
        return sum(pos)/len(pos)

    @staticmethod
    def get_orthogonal_projected_point_one_line(line_left_point, line_right_point, point):
        line_left_point = np.array(line_left_point)
        line_right_point = np.array(line_right_point)
        point = np.array(point)

        if all(line_left_point == line_right_point):  # this should not happen, but for robustness:
            return line_left_point

        # move left position of line to origin
        v = np.array([line_right_point - line_left_point]).T  # position a column matrix
        v_matrix = v.dot(v.T)  # matrix of v multiplied with its transpose
        v_matrix_normed = v_matrix/v.T.dot(v)  # normed by length of v

        p = np.array([point - line_left_point]).T  # position a column matrix
        ort = v_matrix_normed.dot(p)  # orthogonal projection of p on v
        ort = ort.flatten()  # flatten matrix to normal vector
        ort = ort + line_left_point  # move origin back
        return ort

    def get_orthogonal_projected_point_on_opposite_triangle_side_and_centroid(self):
        r1, r2 = self.get_triangle_robots()
        if r1 is None or r2 is None:
            return None, None
        centroid = self.get_centroid(self, r1, r2)
        return self.get_orthogonal_projected_point_one_line(r1.position, r2.position, centroid), centroid

    def get_debug_plot(self, level):
        if level <= 1:  # level 1: nur movement vector
            return super(TriangleGridFormationRobot, self).get_debug_plot(level)

        # movement vector red
        movement_vector_plot = super(TriangleGridFormationRobot, self).get_debug_plot(1)
        movement_vector_plot[-1] = "-b"

        # triangel yellow
        r1, r2 = self.get_triangle_robots()
        if r1 is None or r2 is None:
            triangele_plot = []
        else:
            triangele_plot = self.get_plot_coordinates(self.position, r1.position, r2.position, self.position) + ["-y"]

        if level == 2:  # print triangle yellow (y)
            return triangele_plot

        # orthogonal and centrodid green
        ort, cent = self.get_orthogonal_projected_point_on_opposite_triangle_side_and_centroid()
        if ort is None or cent is None:
            cent_plot = []
            ort_plot = []
        else:
            cent_plot = self.get_plot_coordinates(cent) + ["og"]
            ort_plot = self.get_plot_coordinates(ort) + ["og"]

        if level == 3:
            return ort_plot + cent_plot + movement_vector_plot
        if level == 4:
            return triangele_plot + ort_plot + cent_plot + movement_vector_plot
        if level == 5:
            return triangele_plot + ort_plot + cent_plot

        if cent is None:
            line_tp_cent_plot = []
        else:
            tp = self.look_compute()
            line_tp_cent_plot = [(cent[0], tp[0]), (cent[1], tp[1]), "-g"]

        if level == 6:
            return line_tp_cent_plot + movement_vector_plot
        if level == 7:
            return line_tp_cent_plot + movement_vector_plot + triangele_plot + ort_plot
        if level == 8:
            return triangele_plot + movement_vector_plot + cent_plot + ort_plot
        if level == 10:
            return line_tp_cent_plot + movement_vector_plot + triangele_plot + ort_plot + cent_plot
        return []


class ApproxTriangleGridFormationRobot(TriangleGridFormationRobot):
    name = "Diamond Grid Formation (with smoothing)"

    def look_compute(self):
        target = super(ApproxTriangleGridFormationRobot, self).look_compute()
        vec_to_target = target - self.position
        vec_to_target_scaled = vec_to_target * 0.1  # move only half way towards target position
        new_target = self.position + vec_to_target_scaled
        return new_target