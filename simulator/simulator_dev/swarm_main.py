###########################################################
    # IMPORT
###########################################################
import math
import ast
from math import isclose
from PyQt5.QtCore import pyqtSlot
import utility as util
import matplotlib.pyplot as plt
from simulator.UI.canvas import MplCanvas
from simulator.visualizer import Visualizer
from matplotlib.backends.backend_qt5agg import NavigationToolbar2QT as NavigationToolbar
from simulator.robotmodel import Robotmodel


############################################################
# MAIN WINDOW CLASS
############################################################
class MainWindow(Debug, Ui_MainWindow):
    def __init__(self,
                 swarm=None,
                 time_offset=0,
                 xlimit=None,
                 ylimit=None,
                 dynamic=False,
                 debug_level=0,  # gives the debug level for algorithm debug infos in plot
                 debug_ids=None,  # give the ids, for what robots the debug info should be displayed
                 start_visualizer=True,
                 # when vizualizer is started in sub class, this can be set False in super() call
                 visualizer=None,  # if the visualizer is given, the visualizer is not inited but just set
                 save_directory=None,
                 *args,
                 **kwargs
                 ):
        super(MainWindow, self).__init__(save_directory=save_directory, *args, **kwargs)
        self.setupUi(self)
        self.setWindowTitle("Swarm I/O")  # window title
        self.save_directory = save_directory
        self.timer = QtCore.QTimer()
        self.vizualizer_picture_number = 0
        self.coordinates = [[], []]  # [xcoordinates, ycoordinates]
        self.selected_robot = []
        self.xlim = [0, 10]
        self.ylim = [0, 10]

        scalefactor = 0.05
        self._xoffset = (self.xlim[1] - self.xlim[0]) * scalefactor
        self._yoffset = (self.ylim[1] - self.ylim[0]) * scalefactor
        #####################################################
        # SHOW WINDOW
        #####################################################

        #####################################################
        # CANVAS
        #####################################################
        self.dockWidget.setWindowTitle("Robot Position")
        self.canvas = MplCanvas(self, width=5, height=5, dpi=100)
        self.canvas.axes.axis("equal")

        ######################################################
        # VISUALIZER
        ######################################################
        if start_visualizer:  # start visualizer
            if visualizer is None:
                self.vis = Visualizer(
                    swarm=swarm,
                    debug_level=debug_level,
                    debug_ids=debug_ids,
                    dynamic=dynamic,
                    xlimit=xlimit,
                    ylimit=ylimit,
                    time_offset=time_offset,
                    save_directory=save_directory,
                )
            else:
                self.vis = visualizer
                self.set_gui_text(
                    self.vis.algo_name,
                    0,
                    len(self.vis.swarm.robots),
                )

            #####################################################
            # BUTTONS CONNECTION
            #####################################################
            self.add_checkbox()
            self.toolbar = NavigationToolbar(self.canvas, self)
            self.toolbar.hide()
            self.fitscreenbutton.clicked.connect(self.fit_screen)
            self.RunButton.clicked.connect(self.run)
            self.PauseButton.clicked.connect(self.pause)
            self.PauseButton.setDisabled(True)
            self.robotnextposition_label.setDisabled(True)
            self.text_selectedrobotpos.setDisabled(True)
            self.label_5.setDisabled(True)
            self.text_properties.setDisabled(True)
            self.RunBackwardButton.clicked.connect(self.run_backwards)
            self.StepForwardButton.clicked.connect(self.single_step)
            self.StepBackwardButton.clicked.connect(self.single_backwards_step)
            self.timestep_button.clicked.connect(self.jump_timestep)
            self.adjust_button.clicked.connect(self.adjust_scaling)
            self.exportimage_button.clicked.connect(self.print)
            self.import_button.clicked.connect(self.import_config)
            self.export_button.clicked.connect(self.export_config)
            self.canvas.mpl_connect("button_press_event", self.add_coordinate_click)
            self.canvas.mpl_connect("motion_notify_event", self.add_coordinate_move)
            self.canvas.mpl_connect('motion_notify_event', self.motion_hover)
            self.canvas.mpl_connect('button_press_event', self.motion_hover)
            self.canvas.mpl_connect('button_press_event', self.remove_point_click)
            self.checkBox_2.clicked.connect(self.get_robot_properties)
            self.checkbox_range_circle.clicked.connect(self.get_debug)
            self.checkbox_circle_plot.clicked.connect(self.get_debug)
            self.checkbox_chain_plot.clicked.connect(self.get_debug)
            self.checkbox_enclosing_circle.clicked.connect(self.get_debug)

            #########################################################
            # SET TOOL TIP
            #########################################################
            self.setStyleSheet("QToolTip {\n"
                               "    background-color: white;\n"
                               "    color: black;\n"
                               "    border-style: outset;\n"
                               "    border-width: 2px;\n"
                               "    border-radius: 10px;\n"
                               "}")
            self.RunButton.setToolTip("Start Simulation")
            self.PauseButton.setToolTip("Pause Simulation")
            self.RunBackwardButton.setToolTip("Simulate the swarm backwards")
            self.StepForwardButton.setToolTip("Simulate a single step of the Simulation")
            self.StepBackwardButton.setToolTip("Simulate a single step (backwards) of the Simulation")
            self.import_button.setToolTip("Import the configuration from the text field")
            self.export_button.setToolTip("Export the configuration to the text field")
            self.exportimage_button.setToolTip("Export the configuration to an image")
            self.adjust_button.setToolTip("Adjust the Axis scaling")
            self.timestep_button.setToolTip("Jump to particular time step")
            self.fitscreenbutton.setToolTip("Reset the screen scaling")

    @pyqtSlot()
    def motion_hover(self, event):
        """
        Displays an annotation when the cursor hovers over a point on a scatter plot.

        Args:
            event: A matplotlib event object.
        """
        # Get the x and y coordinates of all robots in the swarm.
        x_coordinates = [
            r.position[0] for r in self.vis.swarm.robots
        ]
        y_coordinates = [
            r.position[1] for r in self.vis.swarm.robots
        ]
        # Add the x and y coordinates of any new points.
        for i in range(len(self.coordinates[0])):
            x_coordinates.append(self.coordinates[0][i])
            y_coordinates.append(self.coordinates[1][i])

        annotation_visbility = self.annotation.get_visible()
        # Check if the cursor is over a point on the scatter plot.
        if event.inaxes is not None:
            x_data, y_data = event.inaxes.get_lines()[0].get_data()
            point_radius = 0.1  # radius of each point in data units
            for x, y in zip(x_data, y_data):
                dx = event.xdata - x
                dy = event.ydata - y
                distance = np.sqrt(dx ** 2 + dy ** 2)
                if distance < point_radius:
                    # If the cursor is over a point, show the annotation for that point.
                    annotation_index = np.argmin(
                        (np.array(x_coordinates) - x) ** 2 + (np.array(y_coordinates) - y) ** 2)
                    x_annotation, y_annotation = x_coordinates[annotation_index], y_coordinates[annotation_index]
                    self.annotation.xy = (x_annotation, y_annotation)
                    text_label = '(x = {0:.4f}, y = {1:.4f})'.format(x_annotation, y_annotation)
                    self.annotation.set_text(text_label)
                    if self.checkBox_2.isChecked() == True:
                        if event.button == 3:
                            self.selected_robot.append((x_annotation, y_annotation))
                            self.text_selectedrobotpos.setText(str(self.selected_robot))
                            left_neighbor = self.get_nearest_neighbor_left((x_annotation, y_annotation))
                            right_neighbor = self.get_nearest_neighbor_right((x_annotation, y_annotation))
                            left_most_neighbor = self.get_leftmost_neighbor((x_annotation, y_annotation))
                            right_most_neighbor = self.get_rightmost_neighbor((x_annotation, y_annotation))
                            self.text_properties.setText(
                                str([(x_annotation, y_annotation), left_neighbor, right_neighbor, left_most_neighbor,
                                     right_most_neighbor]))
                    self.annotation.set_visible(True)
                    self.canvas.draw_idle()
                else:
                    if annotation_visbility:
                        self.annotation.set_visible(False)
                        self.canvas.draw_idle()

    def add_checkbox(self):
        checkbox_list = ['checkbox1']
        label_list = ['Limited Range Circle']
        self.get_checkbox(checkbox_list, label_list)

    def get_robot_properties(self):
        """
        - It will enable the robot properties once toggle button is turn on.
        - If the toggle button turn off the text box is reset.
        :return:
        """
        if self.checkBox_2.isChecked():
            self.robotnextposition_label.setDisabled(False)
            self.text_selectedrobotpos.setDisabled(False)
            self.label_5.setDisabled(False)
            self.text_properties.setDisabled(False)
        else:
            self.text_selectedrobotpos.clear()
            self.text_properties.clear()
            if self.selected_robot:
                self.selected_robot.clear()
            self.robotnextposition_label.setDisabled(True)
            self.text_selectedrobotpos.setDisabled(True)
            self.label_5.setDisabled(True)
            self.text_properties.setDisabled(True)

    def get_nearest_neighbor_right(self, robot):
        """
        Find the right nearest neighbor
        :return: nearest
        """
        robot_list = [
            tuple(r.position) for r in self.vis.swarm.robots
        ]  # get all robots which are in the swarm
        for i in range(
                len(self.coordinates[0])
        ):  # get all robots which are not in the swarm yet
            robot_list.append((self.coordinates[0][i], self.coordinates[1][i]))
        nearest = None
        for n in robot_list:
            if n[0] > robot[0] and (nearest is None or n[0] < nearest[0]):
                nearest = n
        return nearest

    def get_nearest_neighbor_left(self, robot):
        """
        Find the left nearest neighbor
        :return: nearest
        """
        robot_list = [
            tuple(r.position) for r in self.vis.swarm.robots
        ]  # get all robots which are in the swarm
        for i in range(
                len(self.coordinates[0])
        ):  # get all robots which are not in the swarm yet
            robot_list.append((self.coordinates[0][i], self.coordinates[1][i]))
        nearest = None
        for n in robot_list:
            if n[0] < robot[0] and (nearest is None or n[0] > nearest[0]):
                nearest = n
        return nearest

    def get_rightmost_neighbor(self, robot):
        """
        Find the right most neighbor
        :return: nearest
        """
        robot_list = [
            tuple(r.position) for r in self.vis.swarm.robots
        ]  # get all robots which are in the swarm
        for i in range(
                len(self.coordinates[0])
        ):  # get all robots which are not in the swarm yet
            robot_list.append((self.coordinates[0][i], self.coordinates[1][i]))
        rightmost = robot
        for n in robot_list:
            if n[0] > rightmost[0]:
                rightmost = n
        return rightmost

    def get_leftmost_neighbor(self, robot):
        """
        Find the left most neighbor
        :return: nearest
        """
        robot_list = [
            tuple(r.position) for r in self.vis.swarm.robots
        ]  # get all robots which are in the swarm
        for i in range(
                len(self.coordinates[0])
        ):  # get all robots which are not in the swarm yet
            robot_list.append((self.coordinates[0][i], self.coordinates[1][i]))
        leftermost = robot
        for n in robot_list:
            if n[0] < leftermost[0]:
                leftermost = n
        return leftermost

    def get_smallest_enclosing_circle(self):
        robot_list = [
            tuple(r.position) for r in self.vis.swarm.robots
        ]  # get all robots which are in the swarm
        for i in range(
                len(self.coordinates[0])
        ):  # get all robots which are not in the swarm yet
            robot_list.append((self.coordinates[0][i], self.coordinates[1][i]))
        minimal_circle = util.smallest_enclosing_circle(robot_list)
        return minimal_circle

    @pyqtSlot()
    def get_range_plot(self):
        """
        Get a debug plot viewing range.
        :return: None
        """
        if self.checkbox_range_circle.isChecked():
            self.Robotmodel = Robotmodel.get_default_robot_model()
            robot_list = [
                tuple(r.position) for r in self.vis.swarm.robots
            ]  # get all robots which are in the swarm
            for i in range(len(self.coordinates[0])):
                # get all robots which are not in the swarm yet
                robot_list.append((self.coordinates[0][i], self.coordinates[1][i]))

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
        Get a debug plot for global section of the circle.
        :return: None
        """
        if self.checkbox_circle_plot.isChecked():
            self.minimal_circle = self.get_smallest_enclosing_circle()
            # Plot the smallest enclosing circle
            circle = plt.Circle(self.minimal_circle.center, self.minimal_circle.radius, edgecolor='#c8ff23',
                                facecolor='none')
            plt.gca().add_patch(circle)
            # Set the aspect ratio to equal for a circular view
            plt.gca().set_aspect('equal')
            plt.plot(self.minimal_circle.center[0], self.minimal_circle.center[1], 'o', color='#c8ff23')
            self.canvas.draw()
        else:
            self.get_debug()

    @pyqtSlot()
    def get_chain_plot(self):
        """
        Get a debug chain plot using the left and right neighbor.
        :return: None
        """
        if self.checkbox_chain_plot.isChecked():
            robot_list = [
                tuple(r.position) for r in self.vis.swarm.robots
            ]  # get all robots which are in the swarm
            for i in range(len(self.coordinates[0])):
                # get all robots which are not in the swarm yet
                robot_list.append((self.coordinates[0][i], self.coordinates[1][i]))

            # Add circles for the viewing ranges
            for r in robot_list:
                left_neighbor = self.get_nearest_neighbor_left(r)
                right_neighbor = self.get_nearest_neighbor_right(r)
                if left_neighbor is not None and right_neighbor is not None:
                    plt.plot([left_neighbor[0], r[0]], [left_neighbor[1], r[1]], '-', color='blue')
                    plt.plot([r[0], right_neighbor[0]], [r[1], right_neighbor[1]], '-', color='blue')
            self.canvas.draw()
        else:
            self.get_debug()

    def get_distance(self, robot1, robot2):
        """
        Find the shortest distance between the two robots.
        :param robot1:
        :param robot2:
        :return:
        """
        return math.sqrt((robot2[0] - robot1[0]) ** 2 + (robot2[1] - robot1[1]) ** 2)

    def get_neighboring_robots(self, robot, robots, viewing_range):
        """
        Get the robot neighbor within the viewing range.
        :param robot:
        :param robots:
        :param viewing_range:
        :return:
        """
        neighbors = []
        for other_robot in robots:
            if other_robot != robot:
                distance = self.get_distance(robot, other_robot)
                if distance <= viewing_range:
                    neighbors.append(other_robot)
        return neighbors

    def get_smallest_enclosing_circle_plot(self):
        if self.checkbox_enclosing_circle.isChecked():
            self.Robotmodel = Robotmodel.get_default_robot_model()
            robot_list = [
                tuple(r.position) for r in self.vis.swarm.robots
            ]  # get all robots which are in the swarm
            for i in range(len(self.coordinates[0])):
                # get all robots which are not in the swarm yet
                robot_list.append((self.coordinates[0][i], self.coordinates[1][i]))
            for r in robot_list:
                points = self.get_neighboring_robots(r, robot_list, self.Robotmodel.viewing_range)
                minimal_circle = util.smallest_enclosing_circle(points)
                circle = plt.Circle(minimal_circle.center, minimal_circle.radius, edgecolor='#c8ff23',
                                    facecolor='none')
                plt.gca().add_patch(circle)
                # Set the aspect ratio to equal for a circular view
                plt.gca().set_aspect('equal')
                plt.plot(minimal_circle.center[0], minimal_circle.center[1], 'o', color='#c8ff23')
                plt.plot([minimal_circle.center[0], r[0]], [minimal_circle.center[1], r[1]], '-', color='#c8ff23')
            self.canvas.draw()
        else:
            self.get_debug()

    def get_debug(self):
        self.reset_plot()
        self.plot()
        if self.checkbox_range_circle.isChecked():
            self.get_range_plot()
        if self.checkbox_circle_plot.isChecked():
            self.get_circle_plot()
        if self.checkbox_chain_plot.isChecked():
            self.get_chain_plot()
        if self.checkbox_enclosing_circle.isChecked():
            self.get_smallest_enclosing_circle_plot()

    def on_checkbox_toggle(self, state):
        checkbox = self.sender()
        if checkbox is not None:
            checkbox_name = next(name for name, cb in self.checkboxes.items() if cb == checkbox)
            if checkbox.isChecked():
                print(f"Checkbox {checkbox_name} is checked")
            else:
                print(f"Checkbox {checkbox_name} is unchecked")
        else:
            print("Error: Invalid checkbox object")

    def print(self):
        """
        Default save option from navigation toolbar2 toke a screenshot of the canvas by clicking export image button
        :return: None
        """
        self.toolbar.save_figure()

    def fit_screen(self):
        """
        Reset the canvas scaling and plot the robot position at present time step
        :return: None
        """
        self.reset_plot_fit()
        self.plot()
        self.get_debug()

    @property
    def vis(self):
        return self._vis

    @vis.setter
    def vis(self, vis):
        """
        - Connect the canvas to the simulator
        - Set X and Y - axies limit in canvas
        - plot the points within the axies
        :param vis: visualizer
        :return: None
        """
        assert isinstance(vis, Visualizer)
        self._vis = vis
        swarm = vis.swarm
        self.vizualizer_picture_number = swarm.timestep

        self.initUI()
        self.reset_plot()
        self.plot()
        self.get_debug()

    def initUI(self):
        """
        Connect canvas to the dock widget and set floating as false
        :return: None
        """
        self.dockWidget.setWidget(self.canvas)
        self.dockWidget.setFloating(False)

    def set_gui_text(
            self, name=None, timestep=None, number_of_robots=None
    ):
        """
        Display the code name, time step and number of robots used for simulation
        :param name: name of the code connects to the label code_name
        :param timestep: time step connects to the label t_visualization
        :param number_of_robots: number of robots used connects to the label
        :return: None
        """
        if not name is None:
            self.code_name.setText(name)
            self.code_name.setWordWrap(True)
        if not timestep is None:
            self.t_visualization.setText(str(timestep))
            self.t_visualization.setWordWrap(True)
        if not number_of_robots is None:
            self.label.setText(str(number_of_robots))
            self.label.setWordWrap(True)

    @pyqtSlot()
    def run(self):
        """
        - Update the co-ordinates using robot chace
        - Start the time step
        - Deactivate the all buttons except pause button
        :return:None
        """
        if self.coordinates != [[], []]:
            self.spawn_robots()
        self.timer = QtCore.QTimer()
        self.timer.setInterval(self.vis.time_offset)
        self.timer.timeout.connect(self.update_plot)
        self.timer.start()
        self.deactivate_buttons()

    def spawn_robots(self):
        """
        - Update the plot with new robot coordinates
        - Visualize the robot current step by adding the visualizer picture number
        - Display robot count in the simulator
        :return: None
        """
        new_robots = []
        xy = set(zip(self.coordinates[0], self.coordinates[1]))
        for (x, y) in xy:
            new_robots.append(self.vis.swarm.add_robot(coordinate=(x, y)))
        print(len(new_robots))

        self.vis.swarm.recalibrate_sp_matrix()
        self.coordinates = [[], []]
        self.reset_plot()
        self.vis.cache_current_step()
        self.plot()
        self.get_debug()
        self.label.setText(str(len(self.vis.swarm.robots)))

    def update_plot(self, backwards=False, vizualizer_picture_number=None):
        """
        - Update the visualization picture number using robot cache
        - If backward is true remove the visualization picture number, do until time step is zero
        :param backwards:
        :param vizualizer_picture_number:
        :return:
        """
        if not vizualizer_picture_number is None:
            if self.vis.swarm.final_state and vizualizer_picture_number >= len(
                    self.vis.vizualized_picture_cache
            ):
                vizualizer_picture_number = len(self.vis.vizualized_picture_cache) - 1
            self.vizualizer_picture_number = vizualizer_picture_number
        elif backwards:
            if self.vizualizer_picture_number > 0:  # there are no negative timesteps
                self.vizualizer_picture_number -= 1
            if self.vizualizer_picture_number == 0:  # interrupt current run through
                self.timer.stop()
                self.activate_buttons()
        else:
            if not (
                    self.vis.swarm.final_state
                    and self.vizualizer_picture_number > self.vis.swarm.final_timestep
            ):
                self.vizualizer_picture_number += 1
            else:
                self.swarm_has_finished()
        data = self.vis.get_data_points(self.vizualizer_picture_number)
        if data["timestep"] == self.vizualizer_picture_number:
            self.t_visualization.setText(str(data["timestep"]))
        else:
            self.t_visualization.setText(
                str(data["timestep"])
                + "(pic_nr = "
                + str(self.vizualizer_picture_number)
                + ")"
            )

        self.reset_plot()
        self.plot()
        self.get_debug()

    def swarm_has_finished(self):
        """
        Stop the timer and activate the deactivated buttons
        :return: None
        """
        self.timer.stop()
        self.activate_buttons()

    def update_visualizer(self, visualizer):
        """
        Update the visualizer content to the simulator such as code name, time step and number of robots
        :param visualizer: swarm visualizer
        :return:
        """
        self.timer.stop()
        self.vis = visualizer

        self.vizualizer_picture_number = 0
        self.set_gui_text(
            timestep=str(self.vizualizer_picture_number),
            number_of_robots=str(len(self.vis.swarm.robots)),
        )

        self.reset_plot()
        self.plot()
        self.get_debug()

    def deactivate_buttons(self):
        """
        - Disable all the buttons in the tool widget except pause button
        - Function execute when the simulation start
        :return: None
        """
        for obj in self.ToolWidget.widget(1).children():
            self._disable_object(obj)

        for obj in self.ToolWidget.widget(2).children():
            self._disable_object(obj)

        for obj in self.ToolWidget.widget(3).children():
            self._disable_object(obj)

        for obj in self.ToolWidget.widget(4).children():
            self._disable_object(obj)

        self.RunButton.setDisabled(True)
        self.RunBackwardButton.setDisabled(True)
        self.StepForwardButton.setDisabled(True)
        self.StepBackwardButton.setDisabled(True)
        self.textBrowser.setDisabled(True)
        self.timestep_button.setDisabled(True)
        self.dockWidget.setDisabled(True)
        self.fitscreenbutton.setDisabled(True)
        self.PauseButton.setDisabled(False)
        self.PauseButton.setStyleSheet("QPushButton {\n"
                                       "    background-color: rgb(11, 137, 255);\n"
                                       "    color: white;\n"
                                       "    border-style: outset;\n"
                                       "    border-width: 5px;\n"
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
        self.RunButton.setStyleSheet("QPushButton {\n"
                                     "    background-color: white;\n"
                                     "    color: black;\n"
                                     "    border-style: outset;\n"
                                     "    border-width: 5px;\n"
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

    def activate_buttons(self):
        """
        - Enable all the buttons in the tool widget except pause button
        - Function execute when simulation stop
        :return: None
        """
        for obj in self.ToolWidget.widget(1).children():
            self._enable_object(obj)

        for obj in self.ToolWidget.widget(2).children():
            self._enable_object(obj)

        for obj in self.ToolWidget.widget(3).children():
            self._enable_object(obj)

        for obj in self.ToolWidget.widget(4).children():
            self._enable_object(obj)

        self.RunButton.setDisabled(False)
        self.RunBackwardButton.setDisabled(False)
        self.StepForwardButton.setDisabled(False)
        self.StepBackwardButton.setDisabled(False)
        self.textBrowser.setDisabled(False)
        self.timestep_button.setDisabled(False)
        self.dockWidget.setDisabled(False)
        self.fitscreenbutton.setDisabled(False)
        self.RunButton.setStyleSheet("QPushButton {\n"
                                     "    background-color: rgb(11, 137, 255);\n"
                                     "    color: white;\n"
                                     "    border-style: outset;\n"
                                     "    border-width: 5px;\n"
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
        self.PauseButton.setStyleSheet("QPushButton {\n"
                                       "    background-color: white;\n"
                                       "    color: black;\n"
                                       "    border-style: outset;\n"
                                       "    border-width: 5px;\n"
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
        self.PauseButton.setDisabled(True)

    def _disable_object(self, object):
        """
        - Disabel the QObject in the widget
        :param object: QObject
        :return: None
        """
        if self._is_disableable(object):
            object.setDisabled(True)

    def _enable_object(self, object):
        """
        - Enable the QObject in the widget
        :param object: QObject
        :return: None
        """
        if self._is_disableable(object):
            object.setDisabled(False)

    def _is_disableable(self, object):
        """
        - QObjects not to be disabled
        :param object: QObject
        :return: QLayouts, QPropertyAnimation
        """
        t = type(object).__name__
        return (
                t != "QLayout"
                and t != "QPropertyAnimation"
                and t != "QGridLayout"
                and t != "QVBoxLayout"
                and t != "QHBoxLayout"
                and t != "QPushButton"
        )

    @pyqtSlot()
    def pause(self):
        """
        - Stop the time step
        - Enable all the buttons in the tool widget except pause button
        :return: None
        """
        self.timer.stop()
        self.activate_buttons()

    @pyqtSlot()
    def run_backwards(self):
        """
        - Run timer reverse order starting from maximum timestep until time step is zero
        - Visualizing picture number remove equal to number of time step reduces
        :return: None
        """
        self.timer = QtCore.QTimer()
        self.timer.setInterval(self.vis.time_offset)
        self.timer.timeout.connect(self.single_backwards_step)
        self.timer.start()
        self.deactivate_buttons()

    @pyqtSlot()
    def single_backwards_step(self):
        """
        - Remove the one visualizer picture number
        :return: None
        """
        self.update_plot(backwards=True)

    @pyqtSlot()
    def single_step(self):
        """
        Add one visualizer picture number
        :return: None
        """
        if self.coordinates != [[], []]:
            self.spawn_robots()
        self.update_plot()

    @pyqtSlot()
    def jump_timestep(self):
        """
        - Jump to particular timestep
        :return:
        """
        t = self.textBrowser.toPlainText()

        try:
            t = int(t)
            if t >= 0:
                self.update_plot(vizualizer_picture_number=t)
            else:
                raise ValueError("negative timestep")
        except ValueError:
            msg = QMessageBox()
            msg.setWindowTitle("Invalid Timestep")
            msg.setText("Timestep has to be a positive integer value.")
            msg.exec_()

    @pyqtSlot()
    def adjust_scaling(self):
        """
        - Connect to the text box one can easily set xmin and ymin manually to scale canvas axies
        - Maximum X and Y limit is constant equal to 10
        :return:
        """
        try:
            xmin = int(self.xmin_textbox.toPlainText())
            xmax = int(self.xmax_textbox.toPlainText())
            ymin = int(self.ymin_textbox.toPlainText())
            ymax = int(self.ymax_textbox.toPlainText())

            self.xlim = [xmin, xmax]
            self.ylim = [ymin, ymax]
        except:
            pass

        self.reset_plot_scale()
        self.plot()
        self.canvas.draw()
        self.get_debug()

    def reset_plot_scale(self):
        """
        Scale the axies at particular point up to maximum X and Y limit 10
        :return:
        """
        self.canvas.axes.cla()
        self.canvas.axes.axis(
            xmin=self.xlim[0] - self._xoffset,
            xmax=self.xlim[1] + self._xoffset,
            ymin=self.ylim[0] - self._yoffset,
            ymax=self.ylim[1] + self._yoffset,
        )
        self.canvas.axes.set_aspect("equal", adjustable="box")

    @pyqtSlot()
    def import_config(self):
        """
        Add the final coordinated to the coordinate dictionary
        :return:
        """
        try:
            coords = ast.literal_eval(self.config_text.toPlainText())
            self.coordinates = [[], []]
            for (x, y) in coords:
                self.coordinates[0].append(x)
                self.coordinates[1].append(y)
            self.reset_plot()
            self.plot()
            self.get_debug()
        except:
            msg = QMessageBox()
            msg.setWindowTitle("Invalid Coordinate String")
            msg.setText(
                "Coordinates have to be of the following pattern: [(x1,y1), (x2,y2), ...]"
            )
            msg.exec_()

    # Overwrite
    @pyqtSlot()
    def export_config(self):
        robot_list = [
            tuple(r.position) for r in self.vis.swarm.robots
        ]  # get all robots which are in the swarm
        for i in range(
                len(self.coordinates[0])
        ):  # get all robots which are not in the swarm yet
            robot_list.append((self.coordinates[0][i], self.coordinates[1][i]))
        self.config_text.setText(
            str(list(set(robot_list)))
        )  # eliminate duplicates and print the robots

    @pyqtSlot()
    def add_coordinate_click(self, event):
        """
        - Add the robot by clicking the left mouse button
        - If ckeckbox is checked then add robot by rounding up the floating point number which aline in a form of grid
        :param event: left click
        :return: None
        """
        if event.button == 1:
            x = event.xdata
            y = event.ydata
            if not x is None and not y is None:
                if self.checkBox.isChecked() == True:
                    self.coordinates[0].append(round(x))
                    self.coordinates[1].append(round(y))
                else:
                    self.coordinates[0].append(x)
                    self.coordinates[1].append(y)
                self.reset_plot()
                self.plot()
                self.get_debug()

    @pyqtSlot()
    def add_coordinate_move(self, event):
        """
        - Add the robot by clicking the left mouse button
        - If ckeckbox is checked then add robot by rounding up the floating point number which aline in a form of grid
        :param event: left click
        :return: None
        """
        if event.button == 1:
            x = event.xdata
            y = event.ydata
            if not x is None and not y is None:
                if self.checkBox.isChecked() == True:
                    self.coordinates[0].append(round(x))
                    self.coordinates[1].append(round(y))
                else:
                    self.coordinates[0].append(x)
                    self.coordinates[1].append(y)
                self.reset_plot()
                self.plot()
                self.get_debug()

    def reset_plot_fit(self):
        """
        - Clear the plot
        - Get the x and Y minimum and maximum limit
        :return:
        """
        self.canvas.axes.cla()
        xmin, xmax, ymin, ymax = self.vis.get_current_x_ylim()
        self.canvas.axes.axis(
            xmin=xmin,
            xmax=xmax,
            ymin=ymin,
            ymax=ymax,
        )
        self.canvas.axes.set_aspect("equal", adjustable="box")

    @pyqtSlot()
    def remove_point_click(self, event):
        if event.button == 3 and event.dblclick:
            x = event.xdata
            y = event.ydata
            if x is not None and y is not None:
                # Iterate over the coordinates and compare with two digits after the decimal point
                for i in range(len(self.coordinates[0])):
                    if isclose(self.coordinates[0][i], x, abs_tol=0.2) and isclose(self.coordinates[1][i], y,
                                                                                    abs_tol=0.2):
                        # Remove the coordinates if a match is found
                        self.coordinates[0].pop(i)
                        self.coordinates[1].pop(i)
                        break  # Exit the loop after the first match

                self.reset_plot()
                self.plot()
                self.get_debug()

