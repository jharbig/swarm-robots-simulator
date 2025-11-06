from simulator.swarm_io import RobotSimulator


class Demo(RobotSimulator):
    def __init__(self, visualizer_generator, *args, **kwargs):
        super(Demo, self).__init__(*args, start_visualizer=False, **kwargs)

        vis = next(visualizer_generator)
        self.visualizer_generator = visualizer_generator
        self.timesteps_over_finished = 0
        self.vis = vis
        self.initUI()
        self.set_gui_text(
            self.vis.algo_name,
            self.vis.algo_description,
            number_of_robots=str(len(self.vis.swarm.robots)),
        )
        self.RunButton.clicked.connect(self.run)

    def swarm_has_finished(self, switch_manually=False):
        if (
            not switch_manually
            and self.vis.timesteps_over_finished > self.timesteps_over_finished
        ):
            # print("wait")
            self.timesteps_over_finished += 1
            return
        # print("change visualizer")
        self.vis = next(self.visualizer_generator)
        self.timesteps_over_finished = 0
        self.set_gui_text(self.vis.algo_name, self.vis.algo_description)
        if not switch_manually:
            self.pause()
            self.run()

    def update_plot(self, backwards=False, vizualizer_picture_number=None):
        # print("call ", backwards, timestep, "max_it: ", self.vis.swarm.max_iterations)
        try:
            if vizualizer_picture_number is not None and vizualizer_picture_number > self.vis.swarm.max_iterations:
                # print("here")
                self.swarm_has_finished(switch_manually=True)
            else:
                super(Demo, self).update_plot(backwards, vizualizer_picture_number)
        except:
            print("Exception while run_step or plotting: skipped to next visualizer.")
            self.swarm_has_finished(switch_manually=True)
