from PyQt5.QtWidgets import QApplication

import utility
from demo.manual_execution_template import *

robotmodel_to_update = Robotmodel(
    viewing_range=4,
    dimensions=None,
    viewing_range_type=None,
    time_model=None,
    grid=None,
    debug=None,
    luminous=None,
    initial_light=None,
    limit_circle_size=None,
)

main_rectangle = util.SwarmCoordinates.rectangle_swarm_empty_middle(11,7)
left_rect_down = utility.SwarmCoordinates.rectangle_swarm_filled(3,1,translate_y=3-0.1, translate_x=0.5)
left_rect_up = utility.SwarmCoordinates.rectangle_swarm_filled(3,1,translate_y=3+0.1, translate_x=0.5)
right_rect_down = utility.SwarmCoordinates.rectangle_swarm_filled(3,1,translate_y=3-0.1, translate_x=0.5+7)
right_rect_up = utility.SwarmCoordinates.rectangle_swarm_filled(3,1,translate_y=3+0.1, translate_x=0.5+7)
two_middle_robots = [(3.5,3), (7,3)]
coords = main_rectangle + left_rect_up + left_rect_down + right_rect_down + right_rect_up + two_middle_robots

s = Swarm(

    robot_coordinates=coords,  # the coordinates
    RobotClass=GoToAvgPosRobot,  # the Robot class
    rm=robotmodel_to_update,  # init the parameters in the robot model above to change defaults

    # some other useful parameters:
    robot_lights=None,
    optimize=True,
    abort_when_execution_finished=False,
    max_iterations=1000,
)

# must be in format script_dict[timestep] = [list of tuple (debug_ids, debug_level)]
# if timestep is not in dict, the timestep is printed once with the last debug setting
script_dict=dict()
script_dict[0] = [([1,2], 2), ([2], 3)]
script_dict[1] = [([1,2], 0), ([2], 3)]
script_dict[3] = [([1,2], 0), ([2], 3)]

vis = ScriptedVisualizer(
    #script_dict=script_dict,
    swarm=s,
    time_offset=100,
    #debug_level=2,
    debug_ids=None,
    dynamic=False,
    #xlimit=(0, 3),
    #ylimit=(0, 3),
)
vis.algo_name = "algorithm_dev"

if __name__ == '__main__':
    app = QApplication(sys.argv)
    form = RobotSimulator(visualizer=vis)
    form.show()
    sys.exit(app.exec_())