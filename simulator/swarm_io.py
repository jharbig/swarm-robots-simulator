###########################################################
# IMPORT
###########################################################
import math
import sys
import ast
from functools import partial
from math import isclose
import numpy as np

from simulator.UI.swarm_UI import *
import simulator.UI.interface_rc
from simulator.UI.debug import *
from simulator.UI.canvas import MplCanvas
from simulator.visualizer import Visualizer
from simulator.secondary_visualizer import Second_Visualizer
from matplotlib.backends.backend_qt5agg import NavigationToolbar2QT as NavigationToolbar


############################################################
# MAIN WINDOW CLASS
############################################################
class RobotSimulator(Debug, Ui_MainWindow):
    """
    RobotSimulator is a PyQt based GUI application that provides a visual interface to simulate and
    visualize the movements of a robot swarm. This class integrates different visual tools, controls,
    and interfaces for user interaction with the simulator.

    Attributes:
        - Many attributes are provided as initialization arguments.
        - coordinates: List containing the x and y coordinates of robots or points.
        - selected_robot: List of selected robots in the GUI.
        - xlim & ylim: Limits for x and y axes for plotting.
        - And many more...

    Methods:
        - motion_hover: Displays an annotation when the cursor hovers over a point on the scatter plot.
        - (And many others that are not visible in the provided code.)
    """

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
                 secondary_visualizer=None,
                 save_directory=None,
                 viewing_range=None,
                 debug_plot=None,
                 *args,
                 **kwargs
                 ):
        super(RobotSimulator, self).__init__(save_directory=save_directory, *args, **kwargs)
        self.setupUi(self)
        self.setWindowTitle("Swarm I/O")  # window title
        self.save_directory = save_directory
        self.timer = QtCore.QTimer()
        self.viewing_range = viewing_range
        self.debug_plot = debug_plot
        self.visual = visualizer
        self.second_visual = secondary_visualizer
        self.Demo = None
        self.vizualizer_picture_number = 0
        self.timesteps_over_finished = 0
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
        self.get_checkbox()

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
            self.toolbar = NavigationToolbar(self.canvas, self)
            self.init_ui()
            self.init_compare()
            self.toolbar.hide()
            self.initial_disable()
            self.intial_compare()
            self.set_debug_plot()
            self.debuginit_ui()
            self.fitscreenbutton.clicked.connect(self.fit_screen)
            self.RunButton.clicked.connect(self.run)
            self.PauseButton.clicked.connect(self.pause)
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
            self.checkboc_Target_plot.clicked.connect(self.get_debug)
            self.checkboxdebug1.clicked.connect(self.get_debug)
            self.checkboxdebug2.clicked.connect(self.get_debug)
            self.checkBox_3.clicked.connect(self.enable_demo)
            self.runallbutton.clicked.connect(self.runall)
            self.runbutton.clicked.connect(self.run)
            self.pause2button.clicked.connect(self.pause)
            self.stfwdbutton.clicked.connect(self.single_backwards_step)
            self.stbwdbutton.clicked.connect(self.single_step)
            self.pushButton.clicked.connect(self.loadPreviousAlgorithm)
            self.pushButton_2.clicked.connect(self.loadNextAlgorithm)
            self.checkBox_4.stateChanged.connect(self.toggle_secondary_canvas)
            self.runbutton_2.clicked.connect(self.run_compare)
            self.pause2button_2.clicked.connect(self.pause_compare)
            self.backbutton_2.clicked.connect(self.run_backwards_sec)
            self.stfwdbutton_2.clicked.connect(self.single_backwards_step_sec)
            self.stbwdbutton_2.clicked.connect(self.single_step_sec)

            self.checkboxdemo1.clicked.connect(self.toggle_algorithm)
            self.checkboxdemo2.clicked.connect(self.toggle_algorithm)
            self.checkboxdemo3.clicked.connect(self.toggle_algorithm)
            self.checkboxdemo4.clicked.connect(self.toggle_algorithm)
            self.checkboxdemo5.clicked.connect(self.toggle_algorithm)
            self.checkboxdemo6.clicked.connect(self.toggle_algorithm)
            self.checkboxdemo7.clicked.connect(self.toggle_algorithm)
            self.checkboxdemo8.clicked.connect(self.toggle_algorithm)
            self.checkboxdemo9.clicked.connect(self.toggle_algorithm)
            self.checkboxdemo10.clicked.connect(self.toggle_algorithm)
            self.checkboxdemo11.clicked.connect(self.toggle_algorithm)
            self.checkboxdemo12.clicked.connect(self.toggle_algorithm)
            self.checkboxdemo13.clicked.connect(self.toggle_algorithm)
            self.checkboxdemo14.clicked.connect(self.toggle_algorithm)
            self.checkboxdemo15.clicked.connect(self.toggle_algorithm)
            self.checkboxdemo16.clicked.connect(self.toggle_algorithm)
            self.checkboxdemo17.clicked.connect(self.toggle_algorithm)
            self.checkboxdemo18.clicked.connect(self.toggle_algorithm)
            self.checkboxdemo19.clicked.connect(self.toggle_algorithm)

            self.checkboxcompare1.clicked.connect(self.checkbox_seccondary_canvas)
            self.checkboxcompare2.clicked.connect(self.checkbox_seccondary_canvas)
            self.checkboxcompare3.clicked.connect(self.checkbox_seccondary_canvas)
            self.checkboxcompare4.clicked.connect(self.checkbox_seccondary_canvas)
            self.checkboxcompare5.clicked.connect(self.checkbox_seccondary_canvas)
            self.checkboxcompare6.clicked.connect(self.checkbox_seccondary_canvas)
            self.checkboxcompare7.clicked.connect(self.checkbox_seccondary_canvas)
            self.checkboxcompare8.clicked.connect(self.checkbox_seccondary_canvas)
            self.checkboxcompare9.clicked.connect(self.checkbox_seccondary_canvas)
            self.checkboxcompare10.clicked.connect(self.checkbox_seccondary_canvas)
            self.checkboxcompare11.clicked.connect(self.checkbox_seccondary_canvas)
            self.checkboxcompare12.clicked.connect(self.checkbox_seccondary_canvas)
            self.checkboxcompare13.clicked.connect(self.checkbox_seccondary_canvas)
            self.checkboxcompare14.clicked.connect(self.checkbox_seccondary_canvas)
            self.checkboxcompare15.clicked.connect(self.checkbox_seccondary_canvas)
            self.checkboxcompare16.clicked.connect(self.checkbox_seccondary_canvas)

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
        Event handler for hovering over the plotting canvas.

        Displays an annotation when the cursor hovers over a point on a scatter plot,
        showing the x and y coordinates of the point. If the right button is clicked,
        it also fetches and displays properties of the selected robot.

        Args:
            event (MouseEvent): The mouse event triggered by the hovering.
        """
        # Get the x and y coordinates of all robots in the swarm.
        x_coordinates = [
            r for r in self.vis.get_data_args(self.vizualizer_picture_number)[0]
        ]
        y_coordinates = [
            r for r in self.vis.get_data_args(self.vizualizer_picture_number)[1]
        ]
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
                            next_position_list = self.vis.next_pos(self.vizualizer_picture_number)
                            next_position_robot_list = [tuple(arr) for arr in next_position_list]
                            next_position = next_position_robot_list[x_coordinates.index(x_annotation)]
                            self.text_properties.setText(
                                str([(x_annotation, y_annotation), next_position, left_neighbor, right_neighbor,
                                     left_most_neighbor,
                                     right_most_neighbor]))
                    self.annotation.set_visible(True)
                    self.canvas.draw_idle()
                else:
                    if annotation_visbility:
                        self.annotation.set_visible(False)
                        self.canvas.draw_idle()

    def checkbox_seccondary_canvas(self):
        if self.checkBox_4.isChecked():
            algorithm = self.toggle_compare()
            second_vis = algorithm()
            self.vis_sec = second_vis
            self.set_gui_text_sec(
                self.vis_sec.algo_name,
                0,
                len(self.vis_sec.swarm.robots)
            )
            self.set_gui_text(
                self.vis.algo_name,
                0,
                len(self.vis.swarm.robots)
            )
            self.updatevisualizer_second(second_vis)
            self.enable_compare()

    def toggle_secondary_canvas(self):
        if self.checkBox_4.isChecked():
            # Add the secondary canvas dock widget to the main window
            # algorithm = self.toggle_compare()
            secondary_vis = None
            if self.second_visual is None:
                self.checkboxcompare1.setChecked(True)
                algorithm = self.toggle_compare()
                secondary_vis = algorithm()
            else:
                secondary_vis = self.second_visual
            self.vis_sec = secondary_vis
            self.set_gui_text_sec(
                self.vis_sec.algo_name,
                0,
                len(self.vis_sec.swarm.robots)
            )
            self.set_gui_text(
                self.vis.algo_name,
                0,
                len(self.vis.swarm.robots)
            )
            self.updatevisualizer_second(secondary_vis)
            self.enable_compare()
        else:
            # Hide the secondary canvas dock widget
            self.secondary_dock_widget.close()
            self.pause_compare()
            self.code_name_4.clear()
            self.code_name_5.clear()
            self.t_visualization_5.clear()
            self.t_visualization_6.clear()
            self.label_rob_4.clear()
            self.label_rob_3.clear()
            self.runbutton_2.setDisabled(True)
            self.pause2button_2.setDisabled(True)
            self.stfwdbutton_2.setDisabled(True)
            self.stbwdbutton_2.setDisabled(True)
            self.backbutton_2.setDisabled(True)
            for obj in self.ToolWidget.widget(1).children():
                self._enable_object(obj)

            for obj in self.ToolWidget.widget(2).children():
                self._enable_object(obj)

            for obj in self.ToolWidget.widget(3).children():
                self._enable_object(obj)

            for obj in self.ToolWidget.widget(0).children():
                self._enable_object(obj)

            for obj in self.ToolWidget.widget(4).children():
                self._enable_object(obj)

    def set_gui_text_sec(
            self, name=None, timestep=None, number_of_robots=None
    ):
        if not name is None:
            self.code_name_4.setText(name)
            self.code_name_4.setWordWrap(True)
        self.t_visualization_5.setText(str(timestep))
        self.t_visualization_5.setWordWrap(True)
        self.label_rob_3.setText(str(number_of_robots))
        self.label_rob_3.setWordWrap(True)

    def initial_disable(self):
        """
        Disables various ui_dev components upon initialization.
        """
        self.PauseButton.setDisabled(True)
        self.robotnextposition_label.setDisabled(True)
        self.text_selectedrobotpos.setDisabled(True)
        self.label_5.setDisabled(True)
        self.text_properties.setDisabled(True)
        self.robotnextposition_label_2.setDisabled(True)
        self.description.setDisabled(True)
        self.t_visualization_2.setDisabled(True)
        self.t_visualization_3.setDisabled(True)
        self.scrollArea.setDisabled(True)
        self.pause2button.setDisabled(True)
        self.runallbutton.setDisabled(True)
        self.code_name_2.setDisabled(True)
        self.stbwdbutton.setDisabled(True)
        self.stfwdbutton.setDisabled(True)
        self.runbutton.setDisabled(True)

    def enable_demo(self):
        """
        Enables the demo mode for the visualizer.

        If the demo mode is unchecked, clears the visualizations and other fields,
        re-enables certain ui_dev components, and updates the main visualizer.
        """
        if self.checkBox_3.isChecked():
            self.activate_demo()
            self.vis = next(self.generate_get_to_know_hni_robots())
            self.Demo = self.generate_get_to_know_hni_robots()

            self.set_gui_text(
                self.vis.algo_name,
                0,
                len(self.vis.swarm.robots),
                self.vis.algo_description
            )
            self.update_visualizer(next(self.generate_get_to_know_hni_robots()))
        else:
            self.code_name_2.clear()
            self.description.clear()
            self.active_vizualizer_functions.clear()
            self.pauseall_algorithm()
            self.t_visualization_2.clear()
            self.t_visualization_3.clear()
            self.robotnextposition_label_2.setDisabled(True)
            self.description.setDisabled(True)
            self.t_visualization_2.setDisabled(True)
            self.t_visualization_3.setDisabled(True)
            self.scrollArea.setDisabled(True)
            self.pause2button.setDisabled(True)
            self.runallbutton.setDisabled(True)
            self.code_name_2.setDisabled(True)
            self.stbwdbutton.setDisabled(True)
            self.stfwdbutton.setDisabled(True)
            for obj in self.ToolWidget.widget(1).children():
                self._enable_object(obj)

            for obj in self.ToolWidget.widget(2).children():
                self._enable_object(obj)

            for obj in self.ToolWidget.widget(3).children():
                self._enable_object(obj)

            for obj in self.ToolWidget.widget(0).children():
                self._enable_object(obj)
            self.vis = self.visual
            self.set_gui_text(
                self.vis.algo_name,
                0,
                len(self.vis.swarm.robots)
            )
            self.update_visualizer(self.visual)

    def disable_demo(self):
        """
        Disables the demo mode by setting various ui_dev components to their default states.
        """
        self.robotnextposition_label_2.setDisabled(True)
        self.description.setDisabled(True)
        self.t_visualization_2.setDisabled(True)
        self.t_visualization_3.setDisabled(True)
        self.pause2button.setDisabled(False)
        self.runallbutton.setDisabled(True)
        self.code_name_2.setDisabled(True)
        self.stbwdbutton.setDisabled(True)
        self.stfwdbutton.setDisabled(True)
        self.runbutton.setDisabled(True)
        self.pause2button.setStyleSheet("QPushButton {\n"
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
        self.runbutton.setStyleSheet("QPushButton {\n"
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
        self.runallbutton.setStyleSheet("QPushButton {\n"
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

        for obj in self.ToolWidget.widget(1).children():
            self._disable_object(obj)

        for obj in self.ToolWidget.widget(2).children():
            self._disable_object(obj)

        for obj in self.ToolWidget.widget(3).children():
            self._enable_object(obj)

        for obj in self.ToolWidget.widget(0).children():
            self._disable_object(obj)

    def activate_demo(self):
        """
        Activates the demo mode by updating the ui_dev components' states and styles.
        """
        self.robotnextposition_label_2.setDisabled(False)
        self.description.setDisabled(False)
        self.t_visualization_2.setDisabled(False)
        self.t_visualization_3.setDisabled(False)
        self.scrollArea.setDisabled(False)
        self.pause2button.setDisabled(True)
        self.runallbutton.setDisabled(False)
        self.code_name_2.setDisabled(False)
        self.stbwdbutton.setDisabled(False)
        self.stfwdbutton.setDisabled(False)
        self.runbutton.setDisabled(False)
        self.runbutton.setStyleSheet("QPushButton {\n"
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
        self.runallbutton.setStyleSheet("QPushButton {\n"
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
        self.pause2button.setStyleSheet("QPushButton {\n"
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

        for obj in self.ToolWidget.widget(1).children():
            self._disable_object(obj)

        for obj in self.ToolWidget.widget(0).children():
            self._disable_object(obj)

    def swarm_has_finished_demo(self, switch_manually=False):
        """
        Handles the actions when the swarm (group of robots) finishes their task in the demo.

        Args:
            switch_manually (bool): Indicates if the switch was done manually. Default is False.
        """
        if (
                not switch_manually
                and self.vis.timesteps_over_finished > self.timesteps_over_finished
        ):
            # print("wait")
            self.timesteps_over_finished += 1
            return

        self.vis = next(self.Demo)
        self.timesteps_over_finished = 0
        self.set_gui_text(
            self.vis.algo_name,
            0,
            len(self.vis.swarm.robots),
            self.vis.algo_description
        )
        if not switch_manually:
            self.pause()
            self.run()

    def get_robot_properties(self):
        """
        Toggle the ui_dev components related to robot properties.

        If the toggle button is turned on, it enables the ui_dev components showing robot properties.
        If turned off, it clears and disables them.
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
        Finds the nearest robot to the right of the given robot.

        Args:
            robot (tuple): The reference robot's coordinates as (x, y).

        Returns:
            tuple: Coordinates of the nearest robot to the right or None if not found.
        """
        robot_list = [
            (r0, r1) for r0, r1 in zip(self.vis.get_data_args(self.vizualizer_picture_number)[0],
                                       self.vis.get_data_args(self.vizualizer_picture_number)[1])
        ]  # get all robots which are in the swarm
        nearest = None
        for n in robot_list:
            if n[0] > robot[0] and (nearest is None or n[0] < nearest[0]):
                nearest = n
        return nearest

    def get_nearest_neighbor_left(self, robot):
        """
        Finds the nearest robot to the left of the given robot.

        Args:
            robot (tuple): The reference robot's coordinates as (x, y).

        Returns:
            tuple: Coordinates of the nearest robot to the left or None if not found.
        """
        robot_list = [
            (r0, r1) for r0, r1 in zip(self.vis.get_data_args(self.vizualizer_picture_number)[0],
                                       self.vis.get_data_args(self.vizualizer_picture_number)[1])
        ]  # get all robots which are in the swarm
        nearest = None
        for n in robot_list:
            if n[0] < robot[0] and (nearest is None or n[0] > nearest[0]):
                nearest = n
        return nearest

    def get_rightmost_neighbor(self, robot):
        """
        Finds the right-most robot in the list relative to the given robot.

        Args:
            robot (tuple): The reference robot's coordinates as (x, y).

        Returns:
            tuple: Coordinates of the right-most robot.
        """
        robot_list = [
            (r0, r1) for r0, r1 in zip(self.vis.get_data_args(self.vizualizer_picture_number)[0],
                                       self.vis.get_data_args(self.vizualizer_picture_number)[1])
        ]  # get all robots which are in the swarm
        rightmost = robot
        for n in robot_list:
            if n[0] > rightmost[0]:
                rightmost = n
        return rightmost

    def get_leftmost_neighbor(self, robot):
        """
        Get the left-most robot from the swarm.

        :param robot: Tuple (x,y) representing the robot's position.
        :return: Tuple representing the leftmost robot's position.
        """
        robot_list = [
            (r0, r1) for r0, r1 in zip(self.vis.get_data_args(self.vizualizer_picture_number)[0],
                                       self.vis.get_data_args(self.vizualizer_picture_number)[1])
        ]  # get all robots which are in the swarm
        leftermost = robot
        for n in robot_list:
            if n[0] < leftermost[0]:
                leftermost = n
        return leftermost

    def print(self):
        """
        Save a screenshot of the canvas using the navigation toolbar's default save option.

        :return: None
        """
        self.toolbar.save_figure()

    def fit_screen(self):
        """
        Reset the canvas scaling and plot the current position of the robots.

        :return: None
        """
        self.reset_plot_fit()
        self.plot()
        self.get_debug()

    @property
    def vis_sec(self):
        """Property getter for the visualizer."""
        return self._vis_sec

    @vis_sec.setter
    def vis_sec(self, vis_sec):
        """
        Connect the canvas to the simulator, set the axis limits, and plot the points.

        :param vis: An instance of the Visualizer class.
        :return: None
        """
        assert isinstance(vis_sec, Second_Visualizer)
        self._vis_sec = vis_sec
        swarm = vis_sec.swarm
        self.vizualizer_picture_number = swarm.timestep
        self.secondary_dock_widget.setWidget(self.second_canvas)
        self.secondary_dock_widget.setFloating(False)
        self.resetplot_second()
        self.plot_second()
        self.secondary_dock_widget.show()

    @property
    def vis(self):
        """Property getter for the visualizer."""
        return self._vis

    @vis.setter
    def vis(self, vis):
        """
        Connect the canvas to the simulator, set the axis limits, and plot the points.

        :param vis: An instance of the Visualizer class.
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
        Connect the canvas to the dock widget and set it as non-floating.

        :return: None
        """
        self.dockWidget.setWidget(self.canvas)
        self.dockWidget.setFloating(False)

    def set_gui_text(
            self, name=None, timestep=None, number_of_robots=None, description=None
    ):
        """
        Display the code name, current time step, and number of robots being used in the simulation.

        :param name: Name of the code.
        :param timestep: Current simulation time step.
        :param number_of_robots: Number of robots in the simulation.
        :param description: Additional description.
        :return: None
        """
        if not name is None:
            if self.checkBox_3.isChecked():
                self.code_name_2.setText(name)
                self.code_name_2.setWordWrap(True)
            elif self.checkBox_4.isChecked():
                self.code_name_5.setText(name)
                self.code_name_5.setWordWrap(True)
            else:
                self.code_name.setText(name)
                self.code_name.setWordWrap(True)

        if not timestep is None:
            if self.checkBox_3.isChecked():
                self.t_visualization_2.setText(str(timestep))
                self.t_visualization_2.setWordWrap(True)
            elif self.checkBox_4.isChecked():
                self.t_visualization_6.setText(str(timestep))
                self.t_visualization_6.setWordWrap(True)
            else:
                self.t_visualization.setText(str(timestep))
                self.t_visualization.setWordWrap(True)
        if not number_of_robots is None:
            if self.checkBox_3.isChecked():
                self.t_visualization_3.setText(str(number_of_robots))
                self.t_visualization_3.setWordWrap(True)
            elif self.checkBox_4.isChecked():
                self.label_rob_4.setText(str(number_of_robots))
                self.label_rob_4.setWordWrap(True)
            else:
                self.label_rob.setText(str(number_of_robots))
                self.label_rob.setWordWrap(True)
        if not description is None:
            if self.checkBox_3.isChecked():
                self.description.clear()
                blue_text = "<span style=\"color:blue;\">{}</span>".format(str(description))
                self.description.append(blue_text)

    @pyqtSlot()
    def run(self):
        """
        Start the simulation. Update coordinates, start the timer, and disable irrelevant buttons.

        :return: None
        """
        if self.coordinates != [[], []]:
            self.spawn_robots()
        self.timer = QtCore.QTimer()
        self.timer.setInterval(self.vis.time_offset)
        self.timer.timeout.connect(self.update_plot)
        self.timer.start()
        if self.checkBox_3.isChecked():
            self.disable_demo()
        else:
            self.deactivate_buttons()

    @pyqtSlot()
    def run_compare(self):
        """
        Start the simulation. Update coordinates, start the timer, and disable irrelevant buttons.

        :return: None
        """
        if self.coordinates != [[], []]:
            self.spawn_robots()
            self.spawn_robots_sec()
        self.timer = QtCore.QTimer()
        self.timer.setInterval(self.vis.time_offset)
        self.timer.setInterval(self.vis_sec.time_offset)
        self.timer.timeout.connect(self.update_plot)
        self.timer.timeout.connect(self.update_plot_sec)
        self.timer.start()
        self.activate_compare()

    def spawn_robots(self):
        """
        Update the plot with new robot coordinates and visualize their current position.

        :return: None
        """
        new_robots = []
        xy = set(zip(self.coordinates[0], self.coordinates[1]))
        for (x, y) in xy:
            new_robots.append(self.vis.swarm.add_robot(coordinate=(x, y)))

        self.vis.swarm.recalibrate_sp_matrix()
        self.coordinates = [[], []]
        self.reset_plot()
        self.vis.cache_current_step()
        self.plot()
        self.get_debug()
        self.label_rob.setText(str(len(self.vis.swarm.robots)))

    def spawn_robots_sec(self):
        """
        Update the plot with new robot coordinates and visualize their current position.

        :return: None
        """
        new_robots = []
        xy = set(zip(self.coordinates[0], self.coordinates[1]))
        for (x, y) in xy:
            new_robots.append(self.vis_sec.swarm.add_robot(coordinate=(x, y)))

        self.vis_sec.swarm.recalibrate_sp_matrix()
        self.coordinates = [[], []]
        self.resetplot_second()
        self.vis_sec.cache_current_step()
        self.plot_second()

    def update_plot_sec(self, backwards=False, vizualizer_picture_number=None):
        """
        Update the secondary visualization according to the current time step.
        If running backward, reduce the time step.

        :param backwards: Flag indicating if simulation is running backward.
        :param vizualizer_picture_number: Picture number to use for visualization.
        :return: None
        """
        # Check if a specific picture number is provided or if we are navigating backwards/forwards
        if vizualizer_picture_number is not None:
            # Adjust the picture number if it's beyond the range of available visualizations
            if self.vis_sec.swarm.final_state and vizualizer_picture_number >= len(
                    self.vis_sec.vizualized_picture_cache):
                vizualizer_picture_number = len(self.vis_sec.vizualized_picture_cache) - 1
            self.vizualizer_picture_number = vizualizer_picture_number
        elif backwards:
            # Ensure we do not go into negative timestep indexes
            if self.vizualizer_picture_number > 0:
                self.vizualizer_picture_number -= 0
            # Optionally, stop the timer if we reach the beginning
            if self.vizualizer_picture_number == 0:
                self.timer.stop()
                self.deactivate_compare()
        else:
            # Move forward unless we've reached the final state and the current timestep
            if not (
                    self.vis_sec.swarm.final_state and self.vizualizer_picture_number > self.vis_sec.swarm.final_timestep):
                self.vizualizer_picture_number += 0
            else:
                # Handle the condition when the swarm has finished
                self.swarm_has_finished()  # Assuming this is a method that handles the end-of-swarm logic

        # Retrieve data for the current visualization step
        data = self.vis_sec.get_data_points(self.vizualizer_picture_number)

        # Update the visualization text based on the current timestep
        # Adjust text fields as necessary to match your ui_dev elements
        if data["timestep"] == self.vizualizer_picture_number:
            self.t_visualization_5.setText(
                str(data["timestep"]))  # Assuming t_visualization_5 is the correct ui_dev element
        else:
            self.t_visualization.setText(
                str(data["timestep"]) + "(pic_nr = " + str(self.vizualizer_picture_number) + ")")

        # Reset and plot the visualization for the secondary display
        self.resetplot_second()  # Assuming this resets the secondary plot
        self.plot_second()  # Assuming this updates/plots the secondary visualization

    def update_plot(self, backwards=False, vizualizer_picture_number=None):
        """
        Update the visualization according to the current time step. If running backward, reduce the time step.

        :param backwards: Flag indicating if simulation is running backward.
        :param vizualizer_picture_number: Picture number to use for visualization.
        :return: None
        """
        if self.checkBox_3.isChecked():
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
                    try:
                        if vizualizer_picture_number is not None and vizualizer_picture_number > self.vis.swarm.max_iterations:
                            # print("here")
                            self.swarm_has_finished_demo(switch_manually=True)
                        else:
                            super(RobotSimulator, self).update_plot(backwards, vizualizer_picture_number)
                    except:
                        print("Exception while run_step or plotting: skipped to next visualizer.")
                        self.swarm_has_finished_demo(switch_manually=True)
            data = self.vis.get_data_points(self.vizualizer_picture_number)
            if data["timestep"] == self.vizualizer_picture_number:
                if self.checkBox_3.isChecked():
                    self.t_visualization_2.setText(str(data["timestep"]))
                else:
                    self.t_visualization.setText(str(data["timestep"]))

            else:
                if self.checkBox_3.isChecked():
                    self.t_visualization_2.setText(
                        str(data["timestep"])
                        + "(pic_nr = "
                        + str(self.vizualizer_picture_number)
                        + ")"
                    )
                else:
                    self.t_visualization.setText(
                        str(data["timestep"])
                        + "(pic_nr = "
                        + str(self.vizualizer_picture_number)
                        + ")"
                    )
                    self.label_rob.setText(str(len(self.vis.swarm.robots)))
        else:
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
                if self.checkBox_3.isChecked():
                    self.t_visualization_2.setText(str(data["timestep"]))
                elif self.checkBox_4.isChecked():
                    self.t_visualization_6.setText(str(data["timestep"]))
                else:
                    self.t_visualization.setText(str(data["timestep"]))

            else:
                if self.checkBox_3.isChecked():
                    self.t_visualization_2.setText(
                        str(data["timestep"])
                        + "(pic_nr = "
                        + str(self.vizualizer_picture_number)
                        + ")"
                    )
                elif self.checkBox_3.isChecked():
                    self.t_visualization_6.setText(
                        str(data["timestep"])
                        + "(pic_nr = "
                        + str(self.vizualizer_picture_number)
                        + ")"
                    )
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
        Called when the simulation ends. Stops the timer and re-activates the deactivated buttons.

        :return: None
        """
        self.timer.stop()
        if self.checkBox_4.isChecked():
            self.deactivate_compare()
        else:
            self.activate_buttons()

    def updatevisualizer_second(self, visualizer):
        """
        Update the simulator's content such as the code name, time step, and number of robots.

        :param visualizer: The swarm visualizer instance.
        :return: None
        """
        self.timer.stop()
        self.vis_sec = visualizer

        self.vizualizer_picture_number = 0
        self.set_gui_text_sec(
            timestep=str(self.vizualizer_picture_number),
            number_of_robots=str(len(self.vis_sec.swarm.robots)),
        )
        self.resetplot_second()
        self.plot_second()

    def update_visualizer(self, visualizer):
        """
        Update the simulator's content such as the code name, time step, and number of robots.

        :param visualizer: The swarm visualizer instance.
        :return: None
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
        Disable all buttons in the GUI except for the pause button. This function is called when the simulation starts.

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
        if self.checkBox_3.isChecked():
            self.activate_demo()
        else:
            self.activate_buttons()

    @pyqtSlot()
    def pause_compare(self):
        """
        - Stop the time step
        - Enable all the buttons in the tool widget except pause button
        :return: None
        """
        self.timer.stop()
        self.deactivate_compare()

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
    def single_backwards_step_sec(self):
        """
        - Remove the one visualizer picture number
        :return: None
        """
        self.update_plot(backwards=True)
        self.update_plot_sec(backwards=True)

    @pyqtSlot()
    def run_backwards_sec(self):
        """
        - Run timer reverse order starting from maximum timestep until time step is zero
        - Visualizing picture number remove equal to number of time step reduces
        :return: None
        """
        self.timer = QtCore.QTimer()
        self.timer.setInterval(self.vis.time_offset)
        self.timer.setInterval(self.vis_sec.time_offset)
        self.timer.timeout.connect(self.single_backwards_step)
        self.timer.timeout.connect(self.single_backwards_step_sec)
        self.timer.start()
        self.activate_compare()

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
    def single_step_sec(self):
        """
        Add one visualizer picture number
        :return: None
        """
        if self.coordinates != [[], []]:
            self.spawn_robots()
            self.spawn_robots_sec()
        self.update_plot()
        self.update_plot_sec()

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
            (r0, r1) for r0, r1 in zip(self.vis.get_data_args(self.vizualizer_picture_number)[0],
                                       self.vis.get_data_args(self.vizualizer_picture_number)[1])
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
        """
        Handle the event when the plot is clicked.

        If a right double-click (button 3) is detected on the plot, this method checks to see if
        the click is close to any point in the list of coordinates stored in self.coordinates.
        If a close match is found, that point is removed.

        Attributes:
        - event (MouseEvent): The mouse event triggered by the click.

        Note: The tolerance for a close match is defined as 0.2 units on both x and y axes.
        """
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
