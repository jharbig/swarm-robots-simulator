from simulator.swarm_io import *

from demo.manual_execution_template import *
from algorithms.chain_formation import ChainFormationRobot

robotmodel_to_update = Robotmodel(
    viewing_range=None,
    dimensions=None,
    viewing_range_type=None,
    time_model=None,
    grid=None,
    debug=None,
    luminous=None,
    dynamic=True,
    step_size=0.3,
    initial_light=None,
    limit_circle_size=None,
)

robot_coordinates = [(0.26983066422947233, 0.9426227958425498), (3.71122652126006, 4.849188467068409),
                     (0.8762976272933015, 2.3555984391282814), (4.692482784126461, 0.9000621306261314),
                     (0.498827038872211, 0.16812668992794766), (0.5728110891805605, 1.7106567778478392),
                     (2.3580037495202717, 4.2568249103663645), (2.1002712321406225, 0.8232613404416195),
                     (3.3762017367628823, 1.109471033319049), (4.311973523891884, 2.17940729638864)]

s = Swarm(

    robot_coordinates=robot_coordinates,  # the coordinates
    RobotClass=ChainFormationRobot,  # the Robot class
    rm=robotmodel_to_update,  # init the parameters in the robot model above to change defaults

    # some other useful parameters:
    robot_lights=None,
    optimize=True,
    abort_when_execution_finished=False,
    max_iterations=300
)

vis = Visualizer(
    # script_dict=script_dict,
    swarm=s,
    time_offset=100,
    #debug_level=2,
    #plot_debug=['next pos'],
    available_plots=['chain plot', 'next pos'],
    debug_ids=None,
    dynamic=False,
    xlimit=(-2, 7),
    ylimit=(-2, 7),
)
vis.algo_name = "Chain formation"

if __name__ == '__main__':
    app = QApplication(sys.argv)
    form = RobotSimulator(visualizer=vis, debug_plot='chain plot')
    form.show()
    sys.exit(app.exec_())
