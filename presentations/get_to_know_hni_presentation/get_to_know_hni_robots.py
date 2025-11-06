from simulator import Robot, Robotmodel
import numpy as np

class WallEMover(Robot):

    name = "WALL-E"

    @staticmethod
    def get_default_robot_model():
        rm = Robot.get_default_robot_model()
        rm.__update__(Robotmodel(luminous=True))
        return rm

    def look_compute(self):
        t = self.swarm.timestep
        base_time = 5
        speed = 0.1
        nee = (3, 1)
        east = (1, 0)
        see = (3, -1)
        sww = (-3, -1)
        west = (-1, 0)
        nww = (-3, 1)
        if t < 5 * base_time:
            return self.get_movement(nee, speed), self.light
        elif t < 8 * base_time:
            return self.get_movement(east, speed), self.light
        elif t < 13 * base_time:
            return self.get_movement(see, speed), self.light
        elif t < 18 * base_time:
            return self.get_movement(sww, speed), self.light
        else:
            return self.get_movement(see, speed), self.light

    def get_movement(self, direction, distance):
        direction = np.array(direction)
        if all(direction == (0,0)):
            return self.position
        direction = direction/np.linalg.norm(direction)
        return self.position + direction*distance