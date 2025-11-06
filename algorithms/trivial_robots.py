from simulator import Robot
import utility as util
import random


class MoveNorthRobot(Robot):
    """
    Simple(Stupid) Robot which inherits from the DefaultRobot.
    """
    name = "Move Up"
    def look_compute(self):
        x = self.position[0]
        y = self.position[1] + 1
        return (x, y)


class RandomMoveRobot(Robot):
    """
    Simple(Random) Robot which inherits from the DefaultRobot.
    """
    name = "Random Movement"
    def look_compute(self):
        a = random.randint(-1,1)
        b = random.randint(-1,1)
        
        x = self.position[0] + a
        y = self.position[1] + b

        return (x, y)


class GoToAvgPosRobotLimitCircle(Robot):
    """
    Simple gathering algorithm that computes the avg position of its neighborhood. This is related to the go-to-the-center-of-the-smallest-enclosing-circle algorithm.
    """
    name = "Got to Average Position"
    def look_compute(self):
        nbh = self.swarm.compute_neighborhood(self)
        
        avg_pos = []
        for i in range(self.rm.dimensions):
            avg_val = 0
            for r in nbh:
                avg_val += r.position[i]
            avg_val /= len(nbh)
            avg_pos.append(avg_val)
        return self.all_limit_circles(tuple(avg_pos))


class GoToAvgPosRobotPlain(Robot):
    """
    Simple gathering algorithm that computes the avg position of its neighborhood. This is related to the go-to-the-center-of-the-smallest-enclosing-circle algorithm.
    """
    name = "Got to Average Position"

    def look_compute(self):
        nbh = self.swarm.compute_neighborhood(self)

        avg_pos = []
        for i in range(self.rm.dimensions):
            avg_val = 0
            for r in nbh:
                avg_val += r.position[i]
            avg_val /= len(nbh)
            avg_pos.append(avg_val)
        return tuple(avg_pos)

class GoToAvgPosRobot(Robot):
    """
    Simple gathering algorithm that computes the avg position of its neighborhood. This is related to the go-to-the-center-of-the-smallest-enclosing-circle algorithm.
    """
    name = "Got to Average Position"

    def look_compute(self):
        nbh = self.swarm.compute_neighborhood(self)

        avg_pos = []
        for i in range(self.rm.dimensions):
            avg_val = 0
            for r in nbh:
                avg_val += r.position[i]
            avg_val /= len(nbh)
            epsilon = 0.5
            avg_val = avg_val * epsilon + self.position[i] * (1-epsilon)
            avg_pos.append(avg_val)
        return tuple(avg_pos)


class DontMoveRobot(Robot):
    name = "Nothing happens"
    @staticmethod
    def check_execution_finished(
        previous_positions, current_positions, previous_lights=None, current_lights=None
    ):
        return False

    def get_debug_plot(self, level):
        if level == 1:
            positions = util.robot_positions(self.swarm.robots)
            global_sec = util.smallest_enclosing_circle(positions)
            return self.get_circle_plot(global_sec.radius, global_sec.center)
        return []
