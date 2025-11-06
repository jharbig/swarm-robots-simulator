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

robot_coordinates = [(1.0305829687102368, 1.762073048703849), (4.608343858428864, 3.1416240661559423), (1.5243198227404982, 3.9941140090743907), (2.0737247688993143, 4.922351090058709), (1.52208569419968, 4.020295898300657), (2.7217003570764304, 1.1179144435467907), (4.678507423937541, 1.2226679778400946), (4.482044358445895, 0.13550448564673745), (3.6027667860861694, 4.105290347345051), (1.990692089063712, 0.8745746045071662)]

s = Swarm(

    robot_coordinates=robot_coordinates,  # the coordinates
    RobotClass=MAXChainFormationRobot,  # the Robot class
    rm=robotmodel_to_update,  # init the parameters in the robot model above to change defaults

    # some other useful parameters:
    robot_lights=None,
    optimize=True,
    abort_when_execution_finished=False,
    max_iterations=200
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
vis.algo_name = "MAX Chain formation"

if __name__ == '__main__':
    app = QApplication(sys.argv)
    form = RobotSimulator(visualizer=vis, debug_plot='chain plot')
    form.show()
    sys.exit(app.exec_())
