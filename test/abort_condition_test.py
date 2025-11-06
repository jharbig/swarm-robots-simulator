from utility.abort_conditions import *

def test_abort_when_swarm_in_square_of_size_tau():
    tau = 0.5
    pos_not_abort = [(0,0), (1,1), (0.5, 0.5)]
    assert not AbortCondition.abort_when_swarm_in_square_of_size_tau(pos_not_abort, tau)
    pos_abort = [(1,1), (1.5,1), (1.5, 1.5)]
    assert AbortCondition.abort_when_swarm_in_square_of_size_tau(pos_abort, tau)