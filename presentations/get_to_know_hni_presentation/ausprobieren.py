from algorithms import *
from simulator import Swarm  # , RobotSimulator
from simulator.visualizer import Visualizer
import utility as util
from simulator.swarm_io import RobotSimulator
from PyQt5 import QtWidgets
import sys
import numpy as np
from presentations.get_to_know_hni_presentation.get_to_know_hni_robots import WallEMover
from presentations.get_to_know_hni_presentation.demo_vizualizer_generation import *


def start_vis(vis):
    app = QtWidgets.QApplication.instance()
    if app is None:
        app = QtWidgets.QApplication(sys.argv)

    w = RobotSimulator(start_visualizer=False)
    w.vis = vis
    w.initUI()
    w.set_gui_text(vis.algo_name, vis.algo_description)
    app.exec_()


start_vis(fill_polygon_with_grid_random())

l = [(1, 1), (2, 2), (3, 3), (1, 1), (1, 1)]
print(set(l))
print(l)
for i in range(len(l)):
    l[i] = np.array(l[i])
print(l)
for i in range(len(l)):
    l[i] = tuple(l[i])
print(l)
print(set(l))
