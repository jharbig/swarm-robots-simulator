from PyQt5.QtWidgets import QApplication

from demo.manual_execution_template import *

robotmodel_to_update = Robotmodel(
    viewing_range=3.4,
    dimensions=None,
    viewing_range_type=None,
    time_model=None,
    grid=None,
    debug=None,
    luminous=None,
    initial_light=None,
    limit_circle_size=None,
)

main_rectangle = util.SwarmCoordinates.rectangle_swarm_filled(10,7,0.7)
lower_rectangel = util.SwarmCoordinates.rectangle_swarm_filled(10,10,0.02)
upper_rectangel = util.SwarmCoordinates.rectangle_swarm_filled(10,10,0.02,9*0.7-0.18, 6*0.7-0.18)
coords = main_rectangle + lower_rectangel + upper_rectangel

s = Swarm(

    robot_coordinates=coords,  # the coordinates
    RobotClass=GoToAvgPosRobot,  # the Robot class
    rm=robotmodel_to_update,  # init the parameters in the robot model above to change defaults

    # some other useful parameters:
    robot_lights=None,
    optimize=True,
    abort_when_execution_finished=False,
    max_iterations=100,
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