import numpy as np
from utility.robot_iteration import positions_min_max_coordinate

class AbortCondition:

    @staticmethod
    def abort_when_no_position_changed(previous_positions, current_positions):
        res = True
        for pp, cp in zip(previous_positions, current_positions):
            pp = np.array(pp)
            cp = np.array(cp)
            if not all(pp == cp):
                res = False
        return res

    @staticmethod
    def abort_when_summed_movement_smaller_threshold(previous_positions, current_positions, threshold):
        sum_movement = 0
        for pp, cp in zip(previous_positions, current_positions):
            pp = np.array(pp)
            cp = np.array(cp)
            sum_movement += np.linalg.norm(pp - cp)
        return sum_movement <= threshold

    @staticmethod
    def abort_when_minimal_different_positions_is_reached(previous_positions, current_positions, min_number):
        s = set(current_positions)
        if len(s) <= min_number:
            return True
        return False

    @staticmethod
    def abort_when_swarm_in_square_of_size_tau(current_positions, threshold):
        min_pos, max_pos = positions_min_max_coordinate(current_positions)
        diff_pos = max_pos - min_pos
        if diff_pos[0] > threshold:
            return False
        if diff_pos[1] > threshold:
            return False
        return True

