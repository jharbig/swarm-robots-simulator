from simulator import PatternRobot, Robotmodel

class ObvGathGrid(PatternRobot):

    name = "Oblivious Gathering on a grid"

    def get_default_robot_model():
        rm = PatternRobot.get_default_robot_model()
        rm.__update__(Robotmodel(viewing_range=7))
        return rm

    def look_compute(self):
        """
        Based on "Gathering Anonymous Oblivious Robots on a Grid" by Jung et al.
        """

        # Rotation
        rotation = None

        # Order is relevant
        diag_pattern = ["Diag_A_i", "Diag_A_ii", "Diag_B"]
        inhibit_pattern = ["inhibit_1", "inhibit_2", "inhibit_3"]
        hv_pattern = ["HV_L2_double", "HV_L1", "HV_L2_single"]

        # Check horizontal/vertical pattern
        for p in hv_pattern:
            if self.match_pattern(p):
                return self.last_matched_target_point

        # check diagonal pattern
        for p in diag_pattern:
            if self.match_pattern(p):
                rotation = self.last_matched_rotation
                target_point = self.last_matched_target_point

                # check if none of the inhibit pattern matches
                for p in inhibit_pattern:
                    if self.match_pattern(p, rotation):
                        return self.position

                return target_point
        return self.position


pat_diag_a_i = """
   EE
  ERXX
 EXXz
EXX
"""
ObvGathGrid.add_pattern(name="Diag_A_i", pattern_str=pat_diag_a_i)
pat_diag_a_ii = """
   EE
  ERXX
 EXXz
 EX
"""
ObvGathGrid.add_pattern(name="Diag_A_ii", pattern_str=pat_diag_a_ii)
pat_diag_b = """
  EE
 ERXX
 EXz
  X
"""
ObvGathGrid.add_pattern(name="Diag_B", pattern_str=pat_diag_b)
pat_hv_l1 = """
 E
ERE
 x
"""
ObvGathGrid.add_pattern(name="HV_L1", pattern_str=pat_hv_l1)
pat_hv_l2_double = """
 EE
EXRE
 xXE
  E
"""
ObvGathGrid.add_pattern(name="HV_L2_double", pattern_str=pat_hv_l2_double)
pat_hv_l2_single = """
 EE
EXRE
 Xx
"""
ObvGathGrid.add_pattern(name="HV_L2_single", pattern_str=pat_hv_l2_single)
pat_inhibit_1 = """
   EX
  EXX
EEXX
RXX
"""
ObvGathGrid.add_pattern(name="inhibit_1", pattern_str=pat_inhibit_1)
pat_inhibit_2 = """
   X
  EX
EEXX
RXX
"""
ObvGathGrid.add_pattern(name="inhibit_2", pattern_str=pat_inhibit_2)
pat_inhibit_3 = """
  X
EEX
RXX
"""
ObvGathGrid.add_pattern(name="inhibit_3", pattern_str=pat_inhibit_3)
