#################################################
    # IMPORT
#################################################
import matplotlib
from PyQt5 import QtWidgets

matplotlib.use("Qt5Agg")

from PyQt5.QtWidgets import *

import os
from simulator.UI.canvas import MplCanvas
import mplcursors


class SwarmInterface(QMainWindow):  # main widget windoe
    def __init__(self, save_directory=None, *args, **kwargs):
        self.annotation = None
        self.save_directory = save_directory
        super().__init__(*args, **kwargs)

        #########################################################
        # CANVAS
        #########################################################
        self.canvas = MplCanvas(self, width=5, height=5, dpi=100)
        self.canvas.axes.axis("equal")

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

    def reset_plot(self):
        """
        - Clear the plot
        - Get the x and Y minimum and maximum limit
        :return:
        """
        xlim = self.canvas.axes.get_xlim()
        ylim = self.canvas.axes.get_ylim()

        self.canvas.axes.cla()

        if xlim == (-0.05500000000000001, 0.05500000000000001) and ylim == (-0.05500000000000001, 0.05500000000000001):
            xmin, xmax, ymin, ymax = self.vis.get_current_x_ylim()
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

    def get_checkbox(self, checkbox_list, label_list):
        i = 4
        j = 4
        self.checkboxes = {}

        for checkbox in checkbox_list:
            i += 1
            self.checkbox = QtWidgets.QCheckBox(self.layoutWidget5)
            self.checkbox.setStyleSheet("QCheckBox::indicator{\n"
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
            self.checkbox.setText("")
            self.checkbox.setObjectName(checkbox)
            self.gridLayout_2.addWidget(self.checkbox, i, 1, 1, 1)

            # Store checkbox object in the dictionary
            self.checkboxes[checkbox] = self.checkbox

            # Connect checkbox signal to slot method
            self.checkbox.stateChanged.connect(self.on_checkbox_toggle)

        for label in label_list:
            j += 1
            self.label = QtWidgets.QLabel(self.layoutWidget5)
            self.label.setObjectName(f"label_{j}")
            self.label.setText(label)
            self.gridLayout_2.addWidget(self.label, j, 0, 1, 1)
