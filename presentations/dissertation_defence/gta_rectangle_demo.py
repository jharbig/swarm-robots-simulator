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

rand_coordinates = util.SwarmCoordinates.random_swarm_not_connected(3, 3, 20)
rectangle_coordinates = util.SwarmCoordinates.rectangle_swarm_empty_middle(10, 10)
opodis_coord = [(1.9990254995223764, 1.2232004168625261), (0.020120159748397426, 2.0436546691262523), (1.8718756421869696, 2.130670379992005), (1.624039167391348, 0.2407492828453115), (1.4574758979722064, 2.369684927245789), (1.1105371222127238, 1.018429415917661), (2.9954789016337613, 2.93720894048608), (1.7737815796670664, 0.3975396053517284), (0.5407137836706479, 1.140773324573045), (1.9825881947973227, 0.6303164622334476), (1.6802390455128584, 1.7731521296858723), (1.32730587969151, 2.7384106302439153), (1.204921901969846, 0.0727550510212096), (2.8252613256955517, 2.6807473976227025), (0.2520592906186936, 1.1648120396289148), (2.626756826120302, 0.8881186259636059), (0.9989047211726517, 0.8023976733946951), (0.5856583062628536, 1.8622655885940764), (2.5036293368600164, 2.8399369427707994), (2.6234564519213626, 1.0051641056554437)]
coords = util.SwarmCoordinates.rectangle_swarm_filled(10,7,0.7)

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