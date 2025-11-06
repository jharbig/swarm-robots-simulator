import numpy as np
from PyQt5 import QtCore
from PyQt5.QtCore import pyqtSlot, QTimer

from simulator.UI.swarm_interface import *


class Demo(SwarmInterface):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.active_vizualizer_functions = []
        self.current_algorithm_index = -1
        #self.scrollArea = QScrollArea(self)
        self.timer = QTimer(self)

    def init_ui(self):
        # Content of the scroll area
        content_widget = QWidget()
        content_layout = QVBoxLayout(content_widget)

        self.checkboxdemo1 = QCheckBox('Go-TO-Center Random', self)
        content_layout.addWidget(self.checkboxdemo1)
        self.checkboxdemo2 = QCheckBox('Go-TO-Center with sec drawn', self)
        content_layout.addWidget(self.checkboxdemo2)
        self.checkboxdemo3 = QCheckBox('Go-TO-Center HNI', self)
        content_layout.addWidget(self.checkboxdemo3)
        self.checkboxdemo4 = QCheckBox('Collisionless Go To Center', self)
        content_layout.addWidget(self.checkboxdemo4)
        self.checkboxdemo5 = QCheckBox('Oblivious Gather Rectangle', self)
        content_layout.addWidget(self.checkboxdemo5)
        self.checkboxdemo6 = QCheckBox('Oblivious Gather Rectangle Slow', self)
        content_layout.addWidget(self.checkboxdemo6)
        self.checkboxdemo7 = QCheckBox('Oblivious Gather Arbitrary', self)
        content_layout.addWidget(self.checkboxdemo7)
        self.checkboxdemo8 = QCheckBox('Oblivious Gather HNI', self)
        content_layout.addWidget(self.checkboxdemo8)
        self.checkboxdemo9 = QCheckBox('MAX Line Formation', self)
        content_layout.addWidget(self.checkboxdemo9)
        self.checkboxdemo10 = QCheckBox('Line Formation', self)
        content_layout.addWidget(self.checkboxdemo10)
        self.checkboxdemo11 = QCheckBox('Triangle Grid Visualizer no Debug Drawn', self)
        content_layout.addWidget(self.checkboxdemo11)
        self.checkboxdemo12 = QCheckBox('Triangle Grid Visualizer', self)
        content_layout.addWidget(self.checkboxdemo12)
        self.checkboxdemo13 = QCheckBox('Triangles Drawn Triangle Grid Formation HNI', self)
        content_layout.addWidget(self.checkboxdemo13)
        self.checkboxdemo14 = QCheckBox('Triangle Grid Visualizer Violent', self)
        content_layout.addWidget(self.checkboxdemo14)
        self.checkboxdemo15 = QCheckBox('Circle Formation Random Input', self)
        content_layout.addWidget(self.checkboxdemo15)
        self.checkboxdemo16 = QCheckBox('Circle Formation With Sec', self)
        content_layout.addWidget(self.checkboxdemo16)
        self.checkboxdemo17 = QCheckBox('Circle Formation HNI', self)
        content_layout.addWidget(self.checkboxdemo17)
        self.checkboxdemo18 = QCheckBox('Fill Polygon With Grid Random', self)
        content_layout.addWidget(self.checkboxdemo18)
        self.checkboxdemo19 = QCheckBox('Walle Vizualizer no Colors', self)
        content_layout.addWidget(self.checkboxdemo19)

        self.scrollArea.setWidget(content_widget)

    def toggle_algorithm(self):
        from presentations.get_to_know_hni_presentation.demo_vizualizer_generation import go_to_center_random, \
            go_to_center_with_sec_drawn, go_to_center_hni, collisionless_go_to_center
        from presentations.get_to_know_hni_presentation.demo_vizualizer_generation import oblivious_gather_rectangle, \
            oblivious_gather_rectangle_slow, oblivious_gather_arbitrary, oblivious_gather_hni
        from presentations.get_to_know_hni_presentation.demo_vizualizer_generation import max_line_formation, line_formation
        from presentations.get_to_know_hni_presentation.demo_vizualizer_generation import triangle_grid_formation_hni, \
            triangle_grid_visualizer_triangles_drawn, triangle_grid_visualizer_violent, \
            triangle_grid_visualizer_no_debug_drawn
        from presentations.get_to_know_hni_presentation.demo_vizualizer_generation import circle_formation_with_sec, \
            circle_formation_random_input, circle_formation_hni
        from presentations.get_to_know_hni_presentation.demo_vizualizer_generation import fill_polygon_with_grid_random, \
            fill_polygon_with_grid
        from presentations.get_to_know_hni_presentation.demo_vizualizer_generation import walle_vizualizer_no_colors, \
            walle_vizualizer_with_colors
        if self.checkboxdemo1.isChecked():
            self.add_algorithm(go_to_center_random)
        else:
            self.remove_algorithm(go_to_center_random)

        if self.checkboxdemo2.isChecked():
            self.add_algorithm(go_to_center_with_sec_drawn)
        else:
            self.remove_algorithm(go_to_center_with_sec_drawn)

        if self.checkboxdemo3.isChecked():
            self.add_algorithm(go_to_center_hni)
        else:
            self.remove_algorithm(go_to_center_hni)

        if self.checkboxdemo4.isChecked():
            self.add_algorithm(collisionless_go_to_center)
        else:
            self.remove_algorithm(collisionless_go_to_center)

        if self.checkboxdemo5.isChecked():
            self.add_algorithm(oblivious_gather_rectangle_slow)
        else:
            self.remove_algorithm(oblivious_gather_rectangle_slow)

        if self.checkboxdemo6.isChecked():
            self.add_algorithm(oblivious_gather_rectangle)
        else:
            self.remove_algorithm(oblivious_gather_rectangle)

        if self.checkboxdemo7.isChecked():
            self.add_algorithm(oblivious_gather_arbitrary)
        else:
            self.remove_algorithm(oblivious_gather_arbitrary)

        if self.checkboxdemo8.isChecked():
            self.add_algorithm(oblivious_gather_hni)
        else:
            self.remove_algorithm(oblivious_gather_hni)

        if self.checkboxdemo9.isChecked():
            self.add_algorithm(max_line_formation)
        else:
            self.remove_algorithm(max_line_formation)

        if self.checkboxdemo10.isChecked():
            self.add_algorithm(line_formation)
        else:
            self.remove_algorithm(line_formation)

        if self.checkboxdemo11.isChecked():
            self.add_algorithm(triangle_grid_visualizer_no_debug_drawn)
        else:
            self.remove_algorithm(triangle_grid_visualizer_no_debug_drawn)

        if self.checkboxdemo12.isChecked():
            self.add_algorithm(triangle_grid_visualizer_triangles_drawn)
        else:
            self.remove_algorithm(triangle_grid_visualizer_triangles_drawn)

        if self.checkboxdemo13.isChecked():
            self.add_algorithm(triangle_grid_formation_hni)
        else:
            self.remove_algorithm(triangle_grid_formation_hni)

        if self.checkboxdemo14.isChecked():
            self.add_algorithm(triangle_grid_visualizer_violent)
        else:
            self.remove_algorithm(triangle_grid_visualizer_violent)

        if self.checkboxdemo15.isChecked():
            self.add_algorithm(circle_formation_random_input)
        else:
            self.remove_algorithm(circle_formation_random_input)

        if self.checkboxdemo16.isChecked():
            self.add_algorithm(circle_formation_with_sec)
        else:
            self.remove_algorithm(circle_formation_with_sec)

        if self.checkboxdemo17.isChecked():
            self.add_algorithm(circle_formation_hni)
        else:
            self.remove_algorithm(circle_formation_hni)

        if self.checkboxdemo18.isChecked():
            self.add_algorithm(fill_polygon_with_grid_random)
        else:
            self.remove_algorithm(fill_polygon_with_grid_random)

        if self.checkboxdemo19.isChecked():
            self.add_algorithm(walle_vizualizer_no_colors)
        else:
            self.remove_algorithm(walle_vizualizer_no_colors)

    def add_algorithm(self, algorithm):
        if algorithm not in self.active_vizualizer_functions:
            self.active_vizualizer_functions.append(algorithm)

    def remove_algorithm(self, algorithm):
        if algorithm in self.active_vizualizer_functions:
            self.active_vizualizer_functions.remove(algorithm)

    def runall_algorithm(self):
        self.checkboxdemo1.setChecked(True)
        self.checkboxdemo2.setChecked(True)
        self.checkboxdemo3.setChecked(True)
        self.checkboxdemo4.setChecked(True)
        self.checkboxdemo5.setChecked(True)
        self.checkboxdemo6.setChecked(True)
        self.checkboxdemo7.setChecked(True)
        self.checkboxdemo8.setChecked(True)
        self.checkboxdemo9.setChecked(True)
        self.checkboxdemo10.setChecked(True)
        self.checkboxdemo11.setChecked(True)
        self.checkboxdemo12.setChecked(True)
        self.checkboxdemo13.setChecked(True)
        self.checkboxdemo14.setChecked(True)
        self.checkboxdemo15.setChecked(True)
        self.checkboxdemo16.setChecked(True)
        self.checkboxdemo17.setChecked(True)
        self.checkboxdemo18.setChecked(True)
        self.checkboxdemo19.setChecked(True)
        self.toggle_algorithm()

    def loadPreviousAlgorithm(self):
        if self.current_algorithm_index > 0:
            self.current_algorithm_index -= 1
            self.loadAlgorithmAtIndex(self.current_algorithm_index)

    def loadNextAlgorithm(self):
        if self.current_algorithm_index < len(self.active_vizualizer_functions) - 1:
            self.current_algorithm_index += 1
            self.loadAlgorithmAtIndex(self.current_algorithm_index)

    def loadAlgorithmAtIndex(self, index):
        # Stop any running visualization
        if self.timer:
            self.timer.stop()
        # Load and run the selected algorithm
        algorithm = self.active_vizualizer_functions[index]
        self.vis = algorithm()  # Instantiate the visualization
        self.set_gui_text(
            self.vis.algo_name,
            0,
            len(self.vis.swarm.robots)
        )
        self.update_visualizer(self.vis)  # Pass the instance directly
        self.run()  # Make sure you have a run method to execute the visualization

    def pauseall_algorithm(self):
        self.checkboxdemo1.setChecked(True)
        self.checkboxdemo2.setChecked(False)
        self.checkboxdemo3.setChecked(False)
        self.checkboxdemo4.setChecked(False)
        self.checkboxdemo5.setChecked(False)
        self.checkboxdemo6.setChecked(False)
        self.checkboxdemo7.setChecked(False)
        self.checkboxdemo8.setChecked(False)
        self.checkboxdemo9.setChecked(False)
        self.checkboxdemo10.setChecked(False)
        self.checkboxdemo11.setChecked(False)
        self.checkboxdemo12.setChecked(False)
        self.checkboxdemo13.setChecked(False)
        self.checkboxdemo14.setChecked(False)
        self.checkboxdemo15.setChecked(False)
        self.checkboxdemo16.setChecked(False)
        self.checkboxdemo17.setChecked(False)
        self.checkboxdemo18.setChecked(False)
        self.checkboxdemo19.setChecked(False)
        self.toggle_algorithm()

    @pyqtSlot()
    def runall(self):
        """
        - Update the co-ordinates using robot chace
        - Start the time step
        - Deactivate the all buttons except pause button
        :return:None
        """
        self.runall_algorithm()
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

    def generate_get_to_know_hni_robots(self, override_max_iteration=None, override_timesteps_over_finished=None):
        self.checkboxdemo1.setChecked(True)
        self.toggle_algorithm()
        while True:
            for index, fun in enumerate(self.active_vizualizer_functions):
                try:
                    vis = fun()
                    self.current_algorithm_index = index
                except:
                    print("Exception while initialize visualizer: skipped to next visualizer.")
                    continue
                if override_max_iteration is not None:
                    vis.swarm.max_iterations = override_max_iteration
                elif vis.swarm.max_iterations is None:
                    vis.swarm.max_iterations = 400
                if override_timesteps_over_finished is not None:
                    vis.timesteps_over_finished = override_timesteps_over_finished
                if vis.swarm.max_iterations == np.inf:
                    vis.swarm.max_iterations = 300
                yield vis
