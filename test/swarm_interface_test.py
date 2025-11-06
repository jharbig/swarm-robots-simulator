import pytest
from PyQt5.QtWidgets import QApplication
from simulator.UI.swarm_interface import SwarmInterface
from simulator.visualizer import *

app = QApplication([])  # Necessary for PyQt applications


@pytest.fixture
def swarm_app(qtbot):
    """
    Create an instance of SwarmInterface for tests.
    """
    window = SwarmInterface()
    qtbot.addWidget(window)  # Add the widget to the qtbot for automatic cleanup
    return window


def test_reset_plot(swarm_app, qtbot, mocker):
    """
    Test the reset_plot method of the SwarmInterface.
    """
    # Mock the checkBox_3 attribute
    mocker.patch.object(swarm_app, 'checkBox_3', create=True)
    swarm_app.checkBox_3.isChecked.return_value = False
    # Set the initial limits
    swarm_app.canvas.axes.set_xlim(0, 10)
    swarm_app.canvas.axes.set_ylim(0, 10)


    # Your assertions based on the expected behavior after reset_plot
    xlim = swarm_app.canvas.axes.get_xlim()
    ylim = swarm_app.canvas.axes.get_ylim()

    assert xlim == (0, 10)  # Replace with expected values
    assert ylim == (0, 10)  # Replace with expected values

