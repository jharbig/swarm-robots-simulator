from algorithms import GoToAvgPosRobot, MoveNorthRobot, RandomMoveRobot
from simulator import Swarm, Robotmodel





def test_run_through():
    coordinates = [(1,1), (2,2), (3,3), (1,3), (2,4), (3,4),(3,5),(3,6)]

    s = Swarm(coordinates, GoToAvgPosRobot, rm=Robotmodel(viewing_range=1.5))
    s.run_step() # TODO intervene visualization
    s.run_step()

    s2 = Swarm(coordinates, MoveNorthRobot, optimize=False)
    s2.run_step()
    s2.run_step()

    s3 = Swarm(coordinates, RandomMoveRobot, optimize=False)
    s3.run_step()
    s3.run_step()