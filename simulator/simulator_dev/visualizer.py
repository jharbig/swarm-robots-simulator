import matplotlib.pyplot as plt
from simulator.swarm import Swarm
from simulator.UI.canvas import MplCanvas
from PyQt5.QtWidgets import *

# matplotlib as base


def plot_swarm(swarm, xlimit=None, ylimit=None):
    # input is a list of robots
    x = []
    y = []
    for r in swarm.robots:
        x.append(r.position[0])
        y.append(r.position[1])

    if xlimit is not None and ylimit is not None:
        plt.xlim(xlimit)
        plt.ylim(ylimit)
        plt.gca().set_aspect("equal", adjustable="box")
    plt.scatter(x, y)
    plt.show()


def print_swarm(swarm):
    if swarm.rm.debug:
        print(swarm)


class Visualizer:

    def __init__(
        self,
        swarm=None,
        time_offset=0,
        xlimit=None,
        ylimit=None,
        dynamic=False,
        debug_level=0,
        debug_ids=None,
        scalefactor=0.05,
        save_directory=None,
    ):
        self.swarm = swarm
        self.time_offset = time_offset
        self.dynamic = dynamic
        if xlimit is None:
            self.xlim = (swarm.min_point[0], swarm.max_point[0])
        else:
            self.xlim = xlimit
        if ylimit is None:
            self.ylim = (swarm.min_point[1], swarm.max_point[1])
        else:
            self.ylim = xlimit

        if any(self._is_infinite(x) for x in self.xlim) or any(
            self._is_infinite(y) for y in self.ylim
        ):
            self.xlim = (0, 10)
            self.ylim = (0, 10)

        self._xoffset = self.xlim[1] - self.xlim[0]
        self._xoffset *= scalefactor
        self._yoffset = self.ylim[1] - self.ylim[0]
        self._yoffset *= scalefactor

        self.debug_ids = debug_ids

        self.debug_level = debug_level

        self.algo_name = "Robot Swarm"
        self.algo_description = ""
        self.timesteps_over_finished = 0

        self.save_directory = save_directory

    @property
    def time_offset(self):
        return self._time_offset

    @time_offset.setter
    def time_offset(self, t):
        if type(t) != int and type(t) != float:
            raise TypeError("Please enter an object of type 'int' or 'float'.")
        if t < 0:
            raise ValueError("Time offset cannot be negative.")
        self._time_offset = t

    @property
    def swarm(self):
        return self._swarm

    @swarm.setter
    def swarm(self, s):
        if not issubclass(type(s), Swarm):
            raise TypeError(
                "Please enter an object of type 'Swarm' or a subclass of it."
            )
        self._swarm = s

    def get_current_x_ylim(self):
        if not self.dynamic:
            xmin = self.xlim[0]
            xmax = self.xlim[1]
            ymin = self.ylim[0]
            ymax = self.ylim[1]
        else:
            minp, maxp = self.swarm.global_min_max_coor()
            xmin = minp[0]
            xmax = maxp[0]
            ymin = minp[1]
            ymax = maxp[1]

        xmin = xmin - self._xoffset
        xmax = xmax + self._xoffset
        ymin = ymin - self._yoffset
        ymax = ymax + self._yoffset
        return xmin, xmax, ymin, ymax

    def get_x_ylim(self, timestep):
        d = self.get_data_points(timestep)
        return d["xmin"], d["xmax"], d["ymin"], d["ymax"]

    def _is_infinite(self, number):
        return str(number) == "inf" or str(number) == "-inf"

    def get_data_points(self, picture_number):
        x = []
        y = []
        color = []
        for r in self.swarm.robots:
            x.append(r.position[0])
            y.append(r.position[1])
            color.append(r.get_plot_color())

        xmin, xmax, ymin, ymax = self.get_current_x_ylim()

        debug_infos = []
        if self.debug_level != 0:
            if self.debug_ids is None:
                robots = self.swarm.robots
            else:
                robots = [self.swarm.robots[i] for i in self.debug_ids]
            for r in robots:
                debug_infos += r.get_debug_plot(self.debug_level)

        global_plot = self.swarm.RobotClass.get_algorithm_specific_global_plot(
            self.swarm
        )

        d = dict(
            x=x,
            y=y,
            colors=color,
            xmin=xmin,
            xmax=xmax,
            ymin=ymin,
            ymax=ymax,
            debug_plot=debug_infos,
            global_plot=global_plot,
            timestep=self.swarm.timestep,
        )

        return d

    def plot(self, x, y, xlim, ylim, colors, debug_plot, global_plot):
        plt.clf()
        plt.xlim(xlim)
        plt.ylim(ylim)
        plt.gca().set_aspect("equal", adjustable="box")
        if len(set(colors)) == 1:
            plt.scatter(x, y, "o" + colors[0])
        else:
            for xc, yc, c in zip(x, y, colors):
                plt.scatter(xc, yc, "o" + c)

        for dp in debug_plot:
            plt.plot(*dp)

        for gp in global_plot:
            plt.plot(*gp)

    def run_step(self):
        d = self.get_data_points(self.swarm.timestep)
        self.plot(**d)

    def run(self):
        while 1:
            self.run_step()
            plt.pause(0.000001 + self.time_offset)
