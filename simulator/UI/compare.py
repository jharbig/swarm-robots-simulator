import sys

from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QMainWindow, QVBoxLayout, QWidget, QCheckBox, QDockWidget

from simulator.UI.secondary_canvas import Secondary_MplCanvas
from simulator.UI.demo import *


class Compare(Demo):
    """
    Debug class, inherited from Demo, which is used for visual debugging of robot simulations.
    """

    def __init__(self, *args, **kwargs):
        """
        Constructor of the Debug class.
        """
        super().__init__(*args, **kwargs)

        self.secondary_canvas = Secondary_MplCanvas(self, width=5, height=5, dpi=100)

        # Create a QDockWidget
        self.secondary_dock_widget = QDockWidget("Secondary Visualizer", self)

        # Add the dock widget to the main window
        self.addDockWidget(Qt.RightDockWidgetArea, self.secondary_dock_widget)
        self.secondary_dock_widget.close()  # Start with the dock widget closed

    def intial_compare(self):
        self.runbutton_2.setDisabled(True)
        self.pause2button_2.setDisabled(True)
        self.stfwdbutton_2.setDisabled(True)
        self.stbwdbutton_2.setDisabled(True)

    def enable_compare(self):
        self.runbutton_2.setDisabled(False)
        self.pause2button_2.setDisabled(False)
        self.stfwdbutton_2.setDisabled(False)
        self.stbwdbutton_2.setDisabled(False)
        for obj in self.ToolWidget.widget(1).children():
            self._disable_object(obj)

        for obj in self.ToolWidget.widget(0).children():
            self._disable_object(obj)

        for obj in self.ToolWidget.widget(4).children():
            self._disable_object(obj)

    def activate_compare(self):
        self.runbutton_2.setDisabled(True)
        self.stfwdbutton_2.setDisabled(True)
        self.stbwdbutton_2.setDisabled(True)
        self.backbutton_2.setDisabled(True)
        self.pause2button_2.setDisabled(False)
        self.pause2button_2.setStyleSheet("QPushButton {\n"
                                        "    background-color: rgb(11, 137, 255);\n"
                                        "    color: white;\n"
                                        "    border-style: outset;\n"
                                        "    border-width: 1px;\n"
                                        "    border-radius: 10px;\n"
                                        "    border-color: gray;\n"
                                        "}\n"
                                        "\n"
                                        "QPushButton:hover{\n"
                                        "    background-color: rgb(4, 155, 255);\n"
                                        "}\n"
                                        "\n"
                                        "QPushButton:pressed{\n"
                                        "    background-color: rgb(100, 170, 255);\n"
                                        "}")
        self.runbutton_2.setStyleSheet("QPushButton {\n"
                                     "    background-color: white;\n"
                                     "    color: black;\n"
                                     "    border-style: outset;\n"
                                     "    border-width: 1px;\n"
                                     "    border-radius: 10px;\n"
                                     "    border-color: gray;\n"
                                     "}\n"
                                     "\n"
                                     "QPushButton:hover{\n"
                                     "    background-color: rgb(4, 155, 255);\n"
                                     "}\n"
                                     "\n"
                                     "QPushButton:pressed{\n"
                                     "    background-color: rgb(100, 170, 255);\n"
                                     "}")

    def deactivate_compare(self):
        self.runbutton_2.setDisabled(False)
        self.stfwdbutton_2.setDisabled(False)
        self.stbwdbutton_2.setDisabled(False)
        self.backbutton_2.setDisabled(False)
        self.pause2button_2.setDisabled(True)
        self.runbutton_2.setStyleSheet("QPushButton {\n"
                                        "    background-color: rgb(11, 137, 255);\n"
                                        "    color: white;\n"
                                        "    border-style: outset;\n"
                                        "    border-width: 1px;\n"
                                        "    border-radius: 10px;\n"
                                        "    border-color: gray;\n"
                                        "}\n"
                                        "\n"
                                        "QPushButton:hover{\n"
                                        "    background-color: rgb(4, 155, 255);\n"
                                        "}\n"
                                        "\n"
                                        "QPushButton:pressed{\n"
                                        "    background-color: rgb(100, 170, 255);\n"
                                        "}")
        self.pause2button_2.setStyleSheet("QPushButton {\n"
                                     "    background-color: white;\n"
                                     "    color: black;\n"
                                     "    border-style: outset;\n"
                                     "    border-width: 1px;\n"
                                     "    border-radius: 10px;\n"
                                     "    border-color: gray;\n"
                                     "}\n"
                                     "\n"
                                     "QPushButton:hover{\n"
                                     "    background-color: rgb(4, 155, 255);\n"
                                     "}\n"
                                     "\n"
                                     "QPushButton:pressed{\n"
                                     "    background-color: rgb(100, 170, 255);\n"
                                     "}")

    def init_compare(self):
        # Content of the scroll area
        content_widget1 = QWidget()
        content_layout1 = QVBoxLayout(content_widget1)

        self.checkboxcompare1 = QCheckBox('Chain Formation', self)
        content_layout1.addWidget(self.checkboxcompare1)
        self.checkboxcompare2 = QCheckBox('Circle Formation (not evenly spread)', self)
        content_layout1.addWidget(self.checkboxcompare2)
        self.checkboxcompare3 = QCheckBox('Circle Formation (evenly spread)', self)
        content_layout1.addWidget(self.checkboxcompare3)
        self.checkboxcompare4 = QCheckBox('Grid in a Polygon', self)
        content_layout1.addWidget(self.checkboxcompare4)
        self.checkboxcompare5 = QCheckBox('Go To Center Gathering', self)
        content_layout1.addWidget(self.checkboxcompare5)
        self.checkboxcompare6 = QCheckBox('MAX Chain Formation', self)
        content_layout1.addWidget(self.checkboxcompare6)
        self.checkboxcompare7 = QCheckBox('Triangle Grid Visualizer Triangles Drawn', self)
        content_layout1.addWidget(self.checkboxcompare7)
        self.checkboxcompare8 = QCheckBox('Triangle Grid Visualizer Violent', self)
        content_layout1.addWidget(self.checkboxcompare8)
        self.checkboxcompare9 = QCheckBox('Go To Center With Sec Drawn', self)
        content_layout1.addWidget(self.checkboxcompare9)
        self.checkboxcompare10 = QCheckBox('Collisionless Go To Center', self)
        content_layout1.addWidget(self.checkboxcompare10)
        self.checkboxcompare11 = QCheckBox('Oblivious Gather Rectangle', self)
        content_layout1.addWidget(self.checkboxcompare11)
        self.checkboxcompare12 = QCheckBox('Oblivious Gather Rectangle Slow', self)
        content_layout1.addWidget(self.checkboxcompare12)
        self.checkboxcompare13 = QCheckBox('Oblivious Gather Arbitrary', self)
        content_layout1.addWidget(self.checkboxcompare13)
        self.checkboxcompare14 = QCheckBox('Line Formation', self)
        content_layout1.addWidget(self.checkboxcompare14)
        self.checkboxcompare15 = QCheckBox('Max Line Formation', self)
        content_layout1.addWidget(self.checkboxcompare15)
        self.checkboxcompare16 = QCheckBox('Fill Polygon With Grid Random', self)
        content_layout1.addWidget(self.checkboxcompare16)

        self.checkboxcompare1.stateChanged.connect(self.checkboxChecked)
        self.checkboxcompare2.stateChanged.connect(self.checkboxChecked)
        self.checkboxcompare3.stateChanged.connect(self.checkboxChecked)
        self.checkboxcompare4.stateChanged.connect(self.checkboxChecked)
        self.checkboxcompare5.stateChanged.connect(self.checkboxChecked)
        self.checkboxcompare6.stateChanged.connect(self.checkboxChecked)
        self.checkboxcompare7.stateChanged.connect(self.checkboxChecked)
        self.checkboxcompare8.stateChanged.connect(self.checkboxChecked)
        self.checkboxcompare9.stateChanged.connect(self.checkboxChecked)
        self.checkboxcompare10.stateChanged.connect(self.checkboxChecked)
        self.checkboxcompare11.stateChanged.connect(self.checkboxChecked)
        self.checkboxcompare12.stateChanged.connect(self.checkboxChecked)
        self.checkboxcompare13.stateChanged.connect(self.checkboxChecked)
        self.checkboxcompare14.stateChanged.connect(self.checkboxChecked)
        self.checkboxcompare15.stateChanged.connect(self.checkboxChecked)
        self.checkboxcompare16.stateChanged.connect(self.checkboxChecked)

        self.scrollArea_2.setWidget(content_widget1)

    def checkboxChecked(self, state):
        # If a checkbox is checked, uncheck all others
        if state == Qt.Checked:
            # List of all checkboxes
            checkboxes = [self.checkboxcompare1, self.checkboxcompare2, self.checkboxcompare3, self.checkboxcompare4,
                          self.checkboxcompare5, self.checkboxcompare6, self.checkboxcompare7, self.checkboxcompare8,
                          self.checkboxcompare9, self.checkboxcompare10, self.checkboxcompare11, self.checkboxcompare12,
                          self.checkboxcompare13, self.checkboxcompare14, self.checkboxcompare15,
                          self.checkboxcompare16]

            # Sender is the checkbox that sent the signal
            sender = self.sender()

            # Uncheck all checkboxes except the sender
            for checkbox in checkboxes:
                if checkbox is not sender:
                    checkbox.setChecked(False)

    def toggle_compare(self):
        global algorithm
        from simulator.UI.visualizer_generation_comparision import chain_formation, circle_formation, circle_formation_even
        from simulator.UI.visualizer_generation_comparision import fill_polygon_with_grid, go_to_center_random, Max_chain_formation
        from simulator.UI.visualizer_generation_comparision import triangle_grid_visualizer_violent, triangle_grid_visualizer_triangles_drawn, go_to_center_with_sec_drawn, collisionless_go_to_center, oblivious_gather_rectangle_slow, oblivious_gather_arbitrary, oblivious_gather_rectangle, line_formation, max_line_formation
        from simulator.UI.visualizer_generation_comparision import fill_polygon_with_grid_random

        if self.checkboxcompare1.isChecked():
            algorithm = chain_formation
        if self.checkboxcompare2.isChecked():
            algorithm = circle_formation
        if self.checkboxcompare3.isChecked():
            algorithm = circle_formation_even
        if self.checkboxcompare4.isChecked():
            algorithm = fill_polygon_with_grid
        if self.checkboxcompare5.isChecked():
            algorithm = go_to_center_random
        if self.checkboxcompare6.isChecked():
            algorithm = Max_chain_formation
        if self.checkboxcompare7.isChecked():
            algorithm = triangle_grid_visualizer_triangles_drawn
        if self.checkboxcompare8.isChecked():
            algorithm = triangle_grid_visualizer_violent
        if self.checkboxcompare9.isChecked():
            algorithm = go_to_center_with_sec_drawn
        if self.checkboxcompare10.isChecked():
            algorithm = collisionless_go_to_center
        if self.checkboxcompare11.isChecked():
            algorithm = oblivious_gather_rectangle
        if self.checkboxcompare12.isChecked():
            algorithm = oblivious_gather_rectangle_slow
        if self.checkboxcompare13.isChecked():
            algorithm = oblivious_gather_arbitrary
        if self.checkboxcompare14.isChecked():
            algorithm = line_formation
        if self.checkboxcompare15.isChecked():
            algorithm = max_line_formation
        if self.checkboxcompare16.isChecked():
            algorithm = fill_polygon_with_grid_random

        return algorithm

