import matplotlib.pyplot as plt
from simulator.swarm import Swarm
from simulator.robot import Robot
from simulator.UI.canvas import MplCanvas


# matplotlib as base
# cache states to enable possible forward/backward steps (ui only)


def plot_swarm(swarm, xlimit=None, ylimit=None):
    # input is a list of robots
    x = []
    y = []
    for r in swarm.robots:
        x.append(r.position[0])
        y.append(r.position[1])

    # plt.plot(range(5)) #necessary?
    if xlimit != None and ylimit != None:
        plt.xlim(xlimit)
        plt.ylim(ylimit)
        plt.gca().set_aspect("equal", adjustable="box")
    plt.scatter(x, y)
    plt.show()


def print_swarm(swarm):
    if swarm.rm.debug:
        print(swarm)


class Visualizer:

    ###################################################################################
    # ------------------- init and property attributes block begins -------------------#
    ###################################################################################
    def __init__(
            self,
            swarm=None,
            time_offset=0,
            xlimit=None,
            ylimit=None,
            dynamic=False,
            debug_level=0,
            plot_debug=None,
            available_plots=None,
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
        if plot_debug is None:
            self.plot_debug = []
        else:
            self.plot_debug = plot_debug

        if available_plots is None:
            self.available_plots = []
        else:
            self.available_plots = available_plots

        self.latest_cached_picture_number = -1
        self.debug_level = debug_level
        self.vizualized_picture_cache = []
        self.next_pos_list = []
        self.cache_current_step()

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

    ###################################################################################
    # ------------------- init and property attributes block ends ---------------------#
    ###################################################################################

    def get_data_points(self, picture_number):
        while self.latest_cached_picture_number < picture_number:
            self.swarm.run_step()
            self.cache_current_step()
        if picture_number < 0:
            raise IndexError("Picture Number is smaller 0")
        return self.vizualized_picture_cache[picture_number]

    def available_plot(self):
        if self.available_plots is not None:
            return self.available_plots

    def get_plot_args(self, timestep):
        data = self.get_data_points(timestep)
        x = data["x"]
        y = data["y"]
        colors = data["colors"]
        if len(set(colors)) == 1:
            pos_plot = [x, y, "o" + colors[0]]
        else:
            pos_plot = []
            for xc, yc, c in zip(x, y, colors):
                pos_plot += [[xc], [yc], "o" + c]

        debug_plot = data["debug_plot"]
        global_plot = data["global_plot"]
        return global_plot + pos_plot + debug_plot

    def get_data_args(self, timestep):
        data = self.get_data_points(timestep)
        x = data["x"]
        y = data["y"]
        return x, y

    def robot_model(self):
        return self.swarm.rm

    def cache_current_step(self):
        x = []
        y = []
        color = []
        for r in self.swarm.robots:
            x.append(r.position[0])
            y.append(r.position[1])
            color.append(r.get_plot_color())

        xmin, xmax, ymin, ymax = self.get_current_x_ylim()

        debug_infos = []

        if self.debug_level != 0 or self.plot_debug:
            if self.debug_ids is None:
                robots = self.swarm.robots
            else:
                robots = [self.swarm.robots[i] for i in self.debug_ids]

            if self.debug_level != 0:
                for r in robots:
                    debug_infos += r.get_debug_plot(self.debug_level)

            if self.plot_debug:
                plot_d = [plot_one.replace(' ', '_') for plot_one in self.plot_debug]
                for r in robots:
                    for plot_one in plot_d:
                        plot_function = getattr(r, plot_one, None)
                        if callable(plot_function):
                            debug_infos += plot_function()
                        else:
                            print(f"Warning: {plot_one} is not a valid debug plot function for robot {r}.")

        global_plot = self.swarm.RobotClass.get_algorithm_specific_global_plot(self.swarm)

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

        self.vizualized_picture_cache.append(d)
        self.next_pos_list.append(self.swarm.get_next_position())
        self.latest_cached_picture_number += 1
        # create the boolean variable has_robot_moved.
        # if next position in update set has_robot_moved true.
        # update the dictionary {d}.
        # Is visualization picture cache required for run backward or it should be dynamic?
        # dynamic plot update required in swarm GUI.

    # TODO enable and disable debug plot not update properly correct this method
    def update_cache_debug_plots(self):
        for step in self.vizualized_picture_cache:
            debug_infos = []
            if self.debug_level != 0 or self.plot_debug:
                if self.debug_ids is None:
                    robots = self.swarm.robots
                else:
                    robots = [self.swarm.robots[i] for i in self.debug_ids]

                if self.debug_level != 0:
                    for r in robots:
                        debug_infos += r.get_debug_plot(self.debug_level)

                if self.plot_debug:
                    plot_d = [plot_one.replace(' ', '_') for plot_one in self.plot_debug]
                    for r in robots:
                        for plot_one in plot_d:
                            plot_function = getattr(r, plot_one, None)
                            if callable(plot_function):
                                debug_infos += plot_function()
                            else:
                                print(f"Warning: {plot_one} is not a valid debug plot function for robot {r}.")

            step['debug_plot'] = debug_infos

    def export_img(self, picture_number):
        canvas = MplCanvas(self, width=5, height=5, dpi=100)
        canvas.axes.axis("equal")
        plot_data = self.get_plot_args(picture_number)
        canvas.axes.plot(*plot_data)

        try:
            if self.save_directory is None:
                raise ValueError("Path has to be set in the script.")
            file = self.algo_name + str(
                picture_number
            )  # TODO option to fix the name of the file (default)
            file = file.replace(" ", "")
            canvas.axes.get_figure().savefig(self.save_directory + file)
        except PermissionError:
            pass

    def next_pos(self, timestep):
        return self.next_pos_list[timestep]

    def plot(self, x, y, xlim, ylim):
        plt.clf()
        plt.xlim(xlim)
        plt.ylim(ylim)
        plt.gca().set_aspect("equal", adjustable="box")
        plt.scatter(x, y)

    def run_step(self):
        d = self.get_data_points(self.latest_cached_picture_number + 1)
        self.plot(**d)

    def run(self):
        while 1:
            self.run_step()
            plt.pause(0.000001 + self.time_offset)

    def debug_levels(self):
        return self.swarm.debug_labels()


