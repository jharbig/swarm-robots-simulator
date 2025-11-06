import pytest
from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import QTimer
from simulator.UI.demo import Demo

# Ensure a QApplication instance exists
app = QApplication([])


@pytest.fixture
def demo():
    return Demo()


def test_init_ui(qtbot, demo):
    qtbot.addWidget(demo)
    demo.init_ui()
    assert demo.checkboxdemo1.text() == 'Go-TO-Center Random'
    # Add similar assertions for other checkboxes as needed


def test_toggle_algorithm(qtbot, demo):
    qtbot.addWidget(demo)
    demo.init_ui()  # ensure that ui_dev is initialized
    demo.checkboxdemo1.setChecked(True)

    demo.toggle_algorithm()
    # Assuming go_to_center_random is a global function available for import
    from presentations.get_to_know_hni_presentation.demo_vizualizer_generation import go_to_center_random
    assert go_to_center_random in demo.active_vizualizer_functions


def test_add_remove_algorithm(qtbot, demo):
    qtbot.addWidget(demo)
    demo.add_algorithm("dummy_algorithm")
    assert "dummy_algorithm" in demo.active_vizualizer_functions
    demo.remove_algorithm("dummy_algorithm")
    assert "dummy_algorithm" not in demo.active_vizualizer_functions


def test_runall_algorithm(qtbot, demo):
    qtbot.addWidget(demo)
    demo.init_ui()  # Ensure that ui_dev is initialized
    demo.runall_algorithm()




