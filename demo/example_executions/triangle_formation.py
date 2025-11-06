from PyQt5.QtWidgets import QApplication

from demo.manual_execution_template import *

robotmodel_to_update = Robotmodel(
    viewing_range=None,
    dimensions=None,
    viewing_range_type=None,
    time_model=None,
    grid=None,
    debug=None,
    luminous=None,
    initial_light=None,
    limit_circle_size=None,
)

rand_coordinates = util.SwarmCoordinates.random_swarm_not_connected(5, 5, 100)
rectangle_coordinates = util.SwarmCoordinates.rectangle_swarm_empty_middle(10, 10)

s = Swarm(

    robot_coordinates=rand_coordinates,  # the coordinates
    RobotClass=ApproxTriangleGridFormationRobot,  # the Robot class
    rm=robotmodel_to_update,  # init the parameters in the robot model above to change defaults

    # some other useful parameters:
    robot_lights=None,
    optimize=True,
    abort_when_execution_finished=True,
    max_iterations=np.inf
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
    debug_level=2,
    debug_ids=None,
    dynamic=False,
    xlimit=(-2, 7),
    ylimit=(-2, 7),
)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    form = RobotSimulator(visualizer=vis)
    form.show()
    sys.exit(app.exec_())