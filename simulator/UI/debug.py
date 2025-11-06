import math

import numpy as np
from PyQt5.QtCore import pyqtSlot

from simulator.UI.compare import *
from simulator.robotmodel import Robotmodel
from simulator.visualizer import Visualizer
import matplotlib.pyplot as plt
import utility as util


class Debug(Compare):
    """
    Debug class, inherited from Demo, which is used for visual debugging of robot simulations.
    """
    def __init__(self, *args, **kwargs):
        """
        Constructor of the Debug class.
        """
        super().__init__(*args, **kwargs)
        self.indecies = []
        self.index = []
        self.track = 1

    def set_debug_plot(self):
        """
        Sets the debug plot based on the string value of `self.debug_plot`.
        """
        if isinstance(self.debug_plot, str):
            if self.debug_plot == 'circle plot':
                self.checkbox_circle_plot.setChecked(True)
                self.get_debug()
            if self.debug_plot == 'chain plot':
                self.checkbox_chain_plot.setChecked(True)
                self.get_debug()
            if self.debug_plot == 'viewing range plot':
                self.checkbox_range_circle.setChecked(True)
                self.get_debug()
            if self.debug_plot == 'smallest enclosing circle':
                self.checkbox_enclosing_circle.setChecked(True)
                self.get_debug()
            if self.debug_plot == 'closed chain plot':
                self.checkboxdebug2.setChecked(True)
                self.get_debug()

    def debuginit_ui(self):
        if self.vis.available_plots is not None:
            # Replace underscores with spaces in the plot names
            self.available_plot = [item.replace('_', ' ') for item in self.vis.available_plots]

            checkbox_widget = QWidget()
            checkbox_layout = QVBoxLayout(checkbox_widget)
            checkbox_layout.setContentsMargins(0, 0, 0, 0)  # Optional: remove margins
            checkbox_layout.setSpacing(10)  # Optional: add spacing between checkboxes

            # Add checkboxes to the layout
            for label in self.available_plot:
                checkbox = QCheckBox(label)
                if self.vis.plot_debug is not None:
                    self.label_plt = [item.replace('_', ' ') for item in self.vis.plot_debug]
                    if label in self.label_plt:
                        checkbox.setChecked(True)
                    checkbox.stateChanged.connect(self.checkbox_state_changed)
                checkbox_layout.addWidget(checkbox)

            # Set the checkbox widget as the widget of the scroll area
            self.scrollArea_3.setWidget(checkbox_widget)

    def checkbox_state_changed(self, state):
        checkbox = self.sender()  # Get the checkbox that sent the signal
        label = checkbox.text().replace(' ', '_')  # Convert spaces to underscores
        if state == Qt.Checked:
            if label not in self.vis.plot_debug:
                self.vis.plot_debug.append(label)
                self.vis.update_cache_debug_plots()
                print(self.vizualizer_picture_number)
                self.update_plot(vizualizer_picture_number= self.vizualizer_picture_number)

        else:
            if label in self.vis.plot_debug:
                self.vis.plot_debug.remove(label)
                self.vis.update_cache_debug_plots()
                self.update_plot(vizualizer_picture_number= self.vizualizer_picture_number)

    @pyqtSlot()
    def get_range_plot(self):
        """
        Visualize the viewing range of robots using a circle.
        """
        if self.checkbox_range_circle.isChecked():
            self.range = self.vis.robot_model()
            if self.range.viewing_range == np.Inf:
                self.Robotmodel = Robotmodel.get_default_robot_model()  # Create an instance of Robotmodel
            else:
                self.Robotmodel = self.range

            # Extracting robot data
            data_args = self.vis.get_data_args(self.vizualizer_picture_number)
            robots = list(zip(data_args[0], data_args[1]))
            if len(self.selected_robot) != 0:

                self.indecies = [i for i, val in enumerate(robots) if val in self.selected_robot]
                if self.track == 1:
                    self.index = self.indecies
                    self.track += 1
                if len(self.indecies) == 0:
                    self.indecies = self.index
            else:
                self.indecies.clear()

            robot_list = robots if not self.indecies else [robots[i] for i in self.indecies]

            # Add circles for the viewing ranges
            for r in robot_list:
                circle = plt.Circle((r[0], r[1]), self.Robotmodel.viewing_range, edgecolor='red', facecolor='none')
                self.canvas.axes.add_artist(circle)

            # Set the aspect ratio to equal to ensure a circular view
            self.canvas.axes.set_aspect('equal')
            self.canvas.draw()
        else:
            self.get_debug()

    @pyqtSlot()
    def get_circle_plot(self):
        """
        Visualize a global section of the circle.
        """
        if self.checkbox_circle_plot.isChecked():
            self.minimal_circle = self.get_smallest_enclosing_circle()
            # Plot the smallest enclosing circle
            circle = plt.Circle(self.minimal_circle.center, self.minimal_circle.radius, edgecolor='#c8ff23',
                                facecolor='none')
            self.canvas.axes.add_artist(circle)
            self.canvas.axes.plot(self.minimal_circle.center[0], self.minimal_circle.center[1], 'o', color='#c8ff23')
            # Set the aspect ratio to equal for a circular view
            self.canvas.axes.set_aspect('equal')
            self.canvas.draw()
        else:
            self.get_debug()

    @pyqtSlot()
    def get_chain_plot(self):
        """
        Visualize robot connections using a chain plot.
        """
        if self.checkbox_chain_plot.isChecked():
            robot_list = [
                (r0, r1) for r0, r1 in zip(self.vis.get_data_args(self.vizualizer_picture_number)[0],
                                           self.vis.get_data_args(self.vizualizer_picture_number)[1])
            ]  # get all robots which are in the swarm
            # Add circles for the viewing ranges
            for r in robot_list:
                left_neighbor = self.get_nearest_neighbor_left(r)
                right_neighbor = self.get_nearest_neighbor_right(r)
                if left_neighbor is not None and right_neighbor is not None:
                    self.canvas.axes.plot([left_neighbor[0], r[0]], [left_neighbor[1], r[1]], '-', color='blue')
                    self.canvas.axes.plot([r[0], right_neighbor[0]], [r[1], right_neighbor[1]], '-', color='blue')
            self.canvas.draw()
        else:
            self.get_debug()

    def get_distance(self, robot1, robot2):
        """
        Calculate the Euclidean distance between two robots.
        :param robot1: First robot's position as a tuple (x, y)
        :param robot2: Second robot's position as a tuple (x, y)
        :return: Distance between robot1 and robot2
        """
        return math.sqrt((robot2[0] - robot1[0]) ** 2 + (robot2[1] - robot1[1]) ** 2)

    def get_neighboring_robots(self, robot, robots, viewing_range):
        """
        Retrieve robots that are neighbors (within a given viewing range) of the provided robot.
        """
        neighbors = []
        for other_robot in robots:
            if other_robot != robot:
                distance = self.get_distance(robot, other_robot)
                if distance <= viewing_range:
                    neighbors.append(other_robot)
        return neighbors

    def get_smallest_enclosing_circle_plot(self):
        """
        Visualize the smallest enclosing circle around a group of robots.
        """
        if self.checkbox_enclosing_circle.isChecked():
            self.range = self.vis.robot_model()
            if self.range.viewing_range == np.Inf:
                self.Robotmodel = Robotmodel.get_default_robot_model()  # Create an instance of Robotmodel
            else:
                self.Robotmodel = self.range

            # Extracting robot data
            data_args = self.vis.get_data_args(self.vizualizer_picture_number)
            robots = list(zip(data_args[0], data_args[1]))
            if len(self.selected_robot) != 0:

                self.indecies = [i for i, val in enumerate(robots) if val in self.selected_robot]
                if self.track == 1:
                    self.index = self.indecies
                    self.track += 1
                if len(self.indecies) == 0:
                    self.indecies = self.index
            else:
                self.indecies.clear()

            # Get next positions
            robot_list = robots if not self.indecies else [robots[i] for i in self.indecies]
            for r in robot_list:
                robots = [
                    (r0, r1) for r0, r1 in zip(self.vis.get_data_args(self.vizualizer_picture_number)[0],
                                               self.vis.get_data_args(self.vizualizer_picture_number)[1])
                ]  # get all robots which are in the swarm
                points = self.get_neighboring_robots(r, robots, self.Robotmodel.viewing_range)
                if not points:
                    return
                minimal_circle = util.smallest_enclosing_circle(points)
                if minimal_circle.center is not None and minimal_circle.radius is not None:
                    circle = plt.Circle(minimal_circle.center, minimal_circle.radius, edgecolor='#c8ff23',
                                        facecolor='none')
                    self.canvas.axes.add_artist(circle)
                    # Set the aspect ratio to equal for a circular view
                    self.canvas.axes.set_aspect('equal')
                    self.canvas.axes.plot(minimal_circle.center[0], minimal_circle.center[1], 'o', color='#c8ff23')
                    self.canvas.axes.plot([minimal_circle.center[0], r[0]], [minimal_circle.center[1], r[1]], '-',
                                          color='#c8ff23')
            self.canvas.draw()
        else:
            self.get_debug()

    def get_target_point_line(self):
        """
        Visualize the trajectory from a robot's current position to its next position.
        """
        if not self.checkboxdebug1.isChecked():
            self.get_debug()  # Assuming this method handles unchecked cases
            return

        # Extracting robot data
        data_args = self.vis.get_data_args(self.vizualizer_picture_number)
        robots = list(zip(data_args[0], data_args[1]))
        if len(self.selected_robot) != 0:

            self.indecies = [i for i, val in enumerate(robots) if val in self.selected_robot]
            if self.track == 1:
                self.index = self.indecies
                self.track += 1
            if len(self.indecies) == 0:
                self.indecies = self.index
        else:
            self.indecies.clear()

        # Get next positions
        robot_list = robots if not self.indecies else [robots[i] for i in self.indecies]
        next_position = self.vis.next_pos(self.vizualizer_picture_number)
        next_position = next_position if not self.indecies else [next_position[i] for i in self.indecies]
        next_position_robot_list = [tuple(arr) for arr in next_position]
        # Draw lines between current and next positions for each robot
        for current_pos, next_pos in zip(robot_list, next_position_robot_list):
            self.canvas.axes.plot([current_pos[0], next_pos[0]],
                                  [current_pos[1], next_pos[1]], '-', color='red')
        self.canvas.draw()

    def get_smallest_enclosing_circle(self):
        """
        Calculate the smallest enclosing circle for all robots in the swarm.

        :return: The smallest circle that encloses all robots.
        """
        robot_list = [
            (r0, r1) for r0, r1 in zip(self.vis.get_data_args(self.vizualizer_picture_number)[0],
                                       self.vis.get_data_args(self.vizualizer_picture_number)[1])
        ]  # get all robots which are in the swarm
        minimal_circle = util.smallest_enclosing_circle(robot_list)
        return minimal_circle

    def get_target_point_point(self):
        """
        Visualize the next position of a robot.
        """
        if not self.checkboc_Target_plot.isChecked():
            self.get_debug()  # Assuming this method handles unchecked cases
            return

        # Extracting robot data
        data_args = self.vis.get_data_args(self.vizualizer_picture_number)
        robots = list(zip(data_args[0], data_args[1]))
        if len(self.selected_robot) != 0:

            self.indecies = [i for i, val in enumerate(robots) if val in self.selected_robot]
            if self.track == 1:
                self.index = self.indecies
                self.track += 1
            if len(self.indecies) == 0:
                self.indecies = self.index
        else:
            self.indecies.clear()

        # Get next positions
        next_position = self.vis.next_pos(self.vizualizer_picture_number)
        next_position = next_position if not self.indecies else [next_position[i] for i in self.indecies]

        # Convert next positions from numpy arrays to tuples
        next_position_robot_list = [tuple(arr) for arr in next_position]

        # Draw points for next positions of each robot
        for next_pos in next_position_robot_list:
            self.canvas.axes.plot(next_pos[0], next_pos[1], 'o', color='red')

        # Refresh the canvas to show the drawn points
        self.canvas.axes.set_aspect('equal')
        self.canvas.draw()

    def get_closed_chain_plot(self):
        """
        Visualize the connection between robots in a closed chain format.
        """
        if not self.checkboxdebug2.isChecked():
            self.get_debug()  # Assuming this method handles unchecked cases
            return

        robot_list = [
            (r0, r1) for r0, r1 in zip(self.vis.get_data_args(self.vizualizer_picture_number)[0],
                                       self.vis.get_data_args(self.vizualizer_picture_number)[1])
        ]  # get all robots which are in the swarm
        # Add circles for the viewing ranges
        for r in robot_list:
            if robot_list.index(r) in [0, len(robot_list) - 1]:
                left_neighbor = robot_list[(robot_list.index(r) - 1) % len(robot_list)]
                right_neighbor = robot_list[(robot_list.index(r) + 1) % len(robot_list)]
            else:
                left_neighbor = robot_list[robot_list.index(r) + 1]
                right_neighbor = robot_list[robot_list.index(r) - 1]
            if left_neighbor is not None and right_neighbor is not None:
                self.canvas.axes.plot([left_neighbor[0], r[0]], [left_neighbor[1], r[1]], '-', color='blue')
                self.canvas.axes.plot([r[0], right_neighbor[0]], [r[1], right_neighbor[1]], '-', color='blue')
        self.canvas.draw()

    def get_debug(self):
        """
        Reset the plot and visualize based on the selected checkboxes.
        """
        self.reset_plot()
        self.plot()
        if self.checkbox_range_circle.isChecked():
            self.get_range_plot()
        if self.checkbox_circle_plot.isChecked():
            self.get_circle_plot()
        if self.checkboc_Target_plot.isChecked():
            self.get_target_point_point()
        if self.checkbox_chain_plot.isChecked():
            self.get_chain_plot()
        if self.checkbox_enclosing_circle.isChecked():
            self.get_smallest_enclosing_circle_plot()
        if self.checkboxdebug1.isChecked():
            self.get_target_point_line()
        if self.checkboxdebug2.isChecked():
            self.get_closed_chain_plot()
