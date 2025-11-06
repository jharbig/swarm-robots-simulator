import pytest
from simulator.UI.demo import Demo
from simulator.UI.debug import Debug
from PyQt5.QtWidgets import QApplication
import numpy as np
from unittest.mock import MagicMock
from simulator.UI.swarm_interface import *

# The instance of QApplication must be created before any GUI elements.
app = QApplication([])


@pytest.fixture
def debug_instance():
    swarm_instance = SwarmInterface(save_directory=None)
    demo_instance = Demo(swarm_instance)
    debug = Debug(demo_instance)
    debug.vis = MagicMock()  # Mocking visualization object.
    debug.canvas = MagicMock()  # Mocking canvas object.
    debug.checkBox_3 = MagicMock()  # Mocking checkBox_3.
    debug.coordinates = [(0, 0), (1, 1)]
    debug.vizualizer_picture_number = 0  # Mocking vizualizer_picture_number.
    debug.checkbox_range_circle = MagicMock()
    debug.checkbox_range_circle.isChecked.return_value = True
    debug.selected_robot = []

    # Additional mock for the problematic method
    debug.vis.get_current_x_ylim.return_value = (0, 1, 0, 1)  # Mock return values

    return debug

def test_set_debug_plot(debug_instance):
    debug_instance.debug_plot = 'circle plot'
    debug_instance.checkbox_circle_plot = MagicMock()
    #debug_instance.set_debug_plot()
    #debug_instance.checkbox_circle_plot.setChecked.assert_called_once_with(True)

def test_get_range_plot(debug_instance):
    debug_instance.checkbox_range_circle = MagicMock()
    debug_instance.checkbox_range_circle.isChecked.return_value = True
    debug_instance.vis.robot_model.return_value = MagicMock(viewing_range=np.Inf)
    debug_instance.vis.get_data_args.return_value = ([1, 2], [3, 4])
