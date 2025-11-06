import numpy as np


def robot_positions(robots):
    """
    Takes a set/list of robots as input and returns the positions of the robots as list
    :param robots: the set of robots
    :return: positions of the robots as list
    """
    return [r.position for r in robots]


def robot_ids(robots):
    """
    Takes a set/list of robots as input and returns the id of the robots as list
    :param robots: the set of robots
    :return: ids of the robots as list
    """
    return [r.id for r in robots]


def robots_to_string(robots):
    """
    Takes a set/list of robots as input and returns the robots as string.
    :param robots: the set of robots
    :return: robots represented as string
    """
    s = ""
    for r in robots:
        s += str(r) + "\n"
    return s


def sort_robots_by_id(robots):
    return sorted(robots, key=lambda r: r.id)


def positions_min_max_coordinate(positions, dimensions=2):
    min_point = [np.inf for _ in range(dimensions)]
    max_point = [-np.inf for _ in range(dimensions)]

    for p in positions:
        for d in range(dimensions):
            val = p[d]
            if val < min_point[d]:
                min_point[d] = val
            val = p[d]
            if val > max_point[d]:
                max_point[d] = val

    return np.array(min_point), np.array(max_point)


