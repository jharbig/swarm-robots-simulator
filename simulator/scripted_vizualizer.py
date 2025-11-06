from simulator.visualizer import Visualizer


class ScriptedVisualizer(Visualizer):

    def __init__(self, script_dict=None, *args, **kwargs):
        if script_dict is not None:
            self.script_dict = script_dict
        else:
            self.script_dict = dict()
        super(ScriptedVisualizer, self).__init__(*args, **kwargs)

    def cache_current_step(self):
        if self.swarm.timestep in self.script_dict:
            for debug_ids, debug_level in self.script_dict[self.swarm.timestep]:
                self.debug_level = debug_level
                self.debug_ids = debug_ids
                super(ScriptedVisualizer, self).cache_current_step()
        else:
            super(ScriptedVisualizer, self).cache_current_step()