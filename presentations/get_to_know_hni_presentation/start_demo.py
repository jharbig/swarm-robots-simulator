from PyQt5.QtWidgets import QApplication

from presentations.get_to_know_hni_presentation.demo_vizualizer_generation import generate_get_to_know_hni_robots
from presentations.get_to_know_hni_presentation.presenter_gui import Demo
from PyQt5 import QtWidgets
import sys


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Demo(visualizer_generator=generate_get_to_know_hni_robots())
    w.show()
    sys.exit(app.exec_())