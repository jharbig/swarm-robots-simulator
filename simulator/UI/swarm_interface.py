#################################################
# IMPORT
#################################################
import matplotlib
from PyQt5 import QtWidgets

matplotlib.use("Qt5Agg")

from PyQt5.QtWidgets import *

import os
from simulator.UI.canvas import MplCanvas
from simulator.UI.secondary_canvas import Secondary_MplCanvas
import mplcursors


class SwarmInterface(QMainWindow):  # main widget windoe
    def __init__(self, save_directory=None, *args, **kwargs):
        self.annotation = None
        self.save_directory = None
        self.reset_plt = False
        super().__init__(*args, **kwargs)

        #########################################################
        # CANVAS
        #########################################################
        self.canvas = MplCanvas(self, width=5, height=5, dpi=100)
        self.canvas.axes.axis("equal")
        self.second_canvas = Secondary_MplCanvas(self, width=5, height=5, dpi=100)
        self.second_canvas.axes.axis("equal")

    @property
    def save_directory(self):
        return self._save_directory

    @save_directory.setter
    def save_directory(self, d):
        if not d is None:
            if d[-1] != "/":
                d += "/"
            if os.path.exists(d):
                # the file is there and is overwritten
                self._save_directory = d
            elif os.access(os.path.dirname(d), os.W_OK):
                # the file does not exists but write privileges are given
                self._save_directory = d
            else:
                # no write privileges given
                raise ValueError("No write privileges for this directory")
        else:
            self._save_directory = d

    def resetplot_second(self):
        self.second_canvas.axes.cla()  # Clear the axes

        # Obtain the current x and y limits from your visualization object
        xmin, xmax, ymin, ymax = self.vis_sec.get_current_x_ylim()

        # Correctly setting the axis limits
        self.second_canvas.axes.set_xlim(xmin, xmax)
        self.second_canvas.axes.set_ylim(ymin, ymax)

        # Set the aspect ratio
        self.second_canvas.axes.set_aspect("equal", adjustable="box")

        # Redraw the canvas if necessary
        self.second_canvas.draw()

    def plot_second(self):
        # Clear the existing plot
        #self.second_canvas.axes.cla()

        # Retrieve plot data for the visualizer
        plot_data = self.vis_sec.get_plot_args(self.vizualizer_picture_number)
        # Check and plot the primary data
        if plot_data and len(plot_data) > 1:  # Ensure there's data to plot
            self.second_canvas.axes.plot(*plot_data)

        # Check and plot additional scatter data
        if self.coordinates and len(self.coordinates) > 1:
            self.second_canvas.axes.scatter(self.coordinates[0], self.coordinates[1])

        # Refresh and redraw the canvas to show the updated plot
        self.second_canvas.draw()

    def reset_plot(self):
        """
        - Clear the plot
        - Get the x and Y minimum and maximum limit
        :return:
        """
        xlim = self.canvas.axes.get_xlim()
        ylim = self.canvas.axes.get_ylim()

        self.canvas.axes.cla()

        if self.checkBox_3.isChecked():
            self.reset_plt = False
            xmin, xmax, ymin, ymax = self.vis.get_current_x_ylim()
        else:
            if not self.reset_plt:
                xmin, xmax, ymin, ymax = self.vis.get_current_x_ylim()
                self.reset_plt = True
            else:
                xmin = xlim[0]
                xmax = xlim[1]
                ymin = ylim[0]
                ymax = ylim[1]

        self.canvas.axes.axis(
            xmin=xmin,
            xmax=xmax,
            ymin=ymin,
            ymax=ymax,
        )
        self.canvas.axes.set_aspect("equal", adjustable="box")

    def plot(self):
        """
        Plot the updated coordinates in the canvas
        :return:
        """
        self.canvas.axes.plot(*self.vis.get_plot_args(self.vizualizer_picture_number))
        if len(self.coordinates) > 0:
            self.canvas.axes.scatter(self.coordinates[0], self.coordinates[1])
        self.canvas.draw()
        self.annotation = self.canvas.axes.annotate(
            text='',
            xy=(0, 0),
            xytext=(15, 15),  # distance from x, y
            textcoords='offset points',
            bbox={'boxstyle': 'round', 'fc': 'w'},
            arrowprops={'arrowstyle': '->'}
        )
        self.annotation.set_visible(False)

    def get_checkbox(self):
        j = 4
        self.checkboxdebug1 = QtWidgets.QCheckBox("", self.layoutWidget5)
        self.checkboxdebug1.setStyleSheet("QCheckBox::indicator{\n"
                                    "    width:20px;\n"
                                    "    height:20px;\n"
                                    "}\n"
                                    "QCheckBox::hover{\n"
                                    "    color:#B31031;\n"
                                    "}\n"
                                    "QCheckBox::indicator:unchecked{\n"
                                    "    image: url(:/Icons/icon/checkbox.png);\n"
                                    "}\n"
                                    "QCheckBox::indicator:unchecked:hover, QCheckBox::indicator:unchecked:pressed{\n"
                                    "    image: url(:/Icons/icon/square.png);\n"
                                    "}\n"
                                    "QCheckBox::indicator:checked{\n"
                                    "    image: url(:/Icons/icon/check.png);\n"
                                    "}\n"
                                    "")
        self.gridLayout_2.addWidget(self.checkboxdebug1, 5, 1, 1, 1)
        self.checkboxdebug2 = QtWidgets.QCheckBox("", self.layoutWidget5)
        self.checkboxdebug2.setStyleSheet("QCheckBox::indicator{\n"
                                    "    width:20px;\n"
                                    "    height:20px;\n"
                                    "}\n"
                                    "QCheckBox::hover{\n"
                                    "    color:#B31031;\n"
                                    "}\n"
                                    "QCheckBox::indicator:unchecked{\n"
                                    "    image: url(:/Icons/icon/checkbox.png);\n"
                                    "}\n"
                                    "QCheckBox::indicator:unchecked:hover, QCheckBox::indicator:unchecked:pressed{\n"
                                    "    image: url(:/Icons/icon/square.png);\n"
                                    "}\n"
                                    "QCheckBox::indicator:checked{\n"
                                    "    image: url(:/Icons/icon/check.png);\n"
                                    "}\n"
                                    "")
        self.gridLayout_2.addWidget(self.checkboxdebug2, 6, 1, 1, 1)
        label_list = ['Target Point (Line)', 'Closed Chain Plot']


        for label in label_list:
            j += 1
            self.label = QtWidgets.QLabel(self.layoutWidget5)
            self.label.setObjectName(f"label_{j}")
            self.label.setText(label)
            self.gridLayout_2.addWidget(self.label, j, 0, 1, 1)
