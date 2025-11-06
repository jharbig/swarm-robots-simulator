from simulator.swarm_io import *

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

rand_coordinates = util.SwarmCoordinates.random_swarm_not_connected(5, 5, 50)

s = Swarm(

    robot_coordinates=rand_coordinates,   # the coordinates
    RobotClass=UniformCircleFormationRobot,  # the Robot class
    rm=robotmodel_to_update,  # init the parameters in the robot model above to change defaults

    # some other useful parameters:
    robot_lights=None,
    optimize=True,
    abort_when_execution_finished=False,
    max_iterations=np.inf
)

# must be in format script_dict[timestep] = [list of tuple (debug_ids, debug_level)]
# if timestep is not in dict, the timestep is printed once with the last debug setting
script_dict = dict()
script_dict[0] = [([1, 2], 2), ([2], 3)]
script_dict[1] = [([1, 2], 0), ([2], 3)]
script_dict[3] = [([1, 2], 0), ([2], 3)]

vis = Visualizer(
    # script_dict=script_dict,
    swarm=s,
    time_offset=100,
    #debug_level=2,
    debug_ids=None,
    dynamic=False,
    xlimit=(-2, 7),
    ylimit=(-2, 7),
)
vis.algo_name = "Circle Formation evenly spread"

secondary_swarm = Swarm(robot_coordinates=rand_coordinates, RobotClass=CircleFormationRobot)
sec_vis = Second_Visualizer(
    # script_dict=script_dict,
    swarm=secondary_swarm,
    time_offset=100,
    debug_level=2,
    debug_ids=None,
    dynamic=False,
    xlimit=(-2, 7),
    ylimit=(-2, 7),
)
sec_vis.algo_name = "Circle Formation (not evenly spread)"

if __name__ == '__main__':
    app = QApplication(sys.argv)
    form = RobotSimulator(visualizer=vis, secondary_visualizer=sec_vis,debug_plot='circle plot')
    form.show()
    sys.exit(app.exec_())
