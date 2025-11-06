from math import sqrt
import numpy as np
import utility.smallest_enclosing_circle as smalest_enclosing_circle
import utility.robot_iteration


def calculate_collision_points(neighborhood, viewing_range, tau, collvec_i):
    """
    function calculate all collision_points on the collision_vector i
    :return array List with all collision points
    """
    coll_points = []
    for j in neighborhood:
        #target = calculate_target_point(viewing_range=viewing_range, robot=j, tau=tau)
        target = j.calculate_target_point()
        if point_on_collvec(collvec_i[0], collvec_i[1], j.position):
            coll_points.append(j.position)
        if point_on_collvec(collvec_i[0], collvec_i[1], target):
            coll_points.append(target)
        intersection_point = vector_intersection(collvec_i[0], collvec_i[1], j.position, target)
        if np.any(intersection_point):
            if point_on_collvec(collvec_i[0], collvec_i[1], intersection_point):
                coll_points.append(intersection_point)
    return coll_points


def point_on_collvec(start, target, point):
    """
    The function checks if the point lies on the start-target vector and between the two points start and target
    :return true or false
    """

    # Check, that start_target vector is not [0,0]
    if (start[0] == point[0] and start[1] == point[1]):
        return True
    if (target[0] == point[0] and target[1] == point[1]):
        return True
    if (start[0] == target[0] and start[1] == target[1]):
        return False

    start_target_vector = [target[0] - start[0], target[1] - start[1]]
    if start_target_vector[0] != 0:
        x = (point[0] - start[0]) / start_target_vector[0]
    else:
        if point[0] != start[0]:
            return False
        else:
            x = 0

    if start_target_vector[1] != 0:
        y = (point[1] - start[1]) / start_target_vector[1]
    else:
        if point[1] != start[1]:
            return False
        else:
            y = 0
    if (x == y):
        if (0 <= x <= 1):
            return True
        else:
            return False
    else:
        if (x == 0 and 0 <= y <= 1):
            return True
        if (y == 0 and 0 <= x <= 1):
            return True

    return False


def vector_intersection(a,b,c,d):
    """
    function returns intersection point between two vectors ab and cd if this point exist
    """
    try:
        t1 = (a[0]-c[0])*(c[1]-d[1])-(a[1]-c[1])*(c[0]-d[0])
        t2 = (a[0]-b[0])*(c[1]-d[1])-(a[1]-b[1])*(c[0]-d[0])
        if t2==0:
            return None
        t = t1/t2
        ab = [b[0]-a[0], b[1]-a[1]]
        intersection_point = [a[0]+t*ab[0], a[1]+t*ab[1]]
        return np.array(intersection_point)
    except Exception as e:
        #print(e)
        return np.array([])


def calculate_target_point(viewing_range, robot, tau):
    """
    go-To-Center Algorithm
    :return target Point, Robots stay connected
    """
    v = viewing_range
    neighborhood = robot.compute_neighborhood(v)
    points = utility.robot_iteration.robot_positions(neighborhood)

    for i in points:
        pair_distance = False
        if i[0] != robot.position[0] or i[1] != robot.position[1]:
            if get_distance(robot.position, i) <= tau / 2:
                pair_distance = True
                #break
    if pair_distance:
        v = v + tau / 2
        neighborhood = robot.compute_neighborhood(v)
        points = utility.robot_iteration.robot_positions(neighborhood)
    minimal_circle = smalest_enclosing_circle.make_circle(points)
    center = minimal_circle.center
    c = robot.all_limit_circles(center)
    if get_distance(robot.position, c) > tau/2:
        return get_point_on_vector(robot.position, c, tau / 2)
    return np.array(c)



def get_distance(a, b):
    """
    Distance between two points
    """
    x = sqrt(pow(a[0] - b[0], 2) + pow(a[1] - b[1], 2))
    return x


def get_point_on_vector(start, target, distance):
    """
    Function return Point on start_target vector with distance to start
    """
    start_target_vector = [target[0] - start[0], target[1] - start[1]]
    if start_target_vector[0]==0 and start_target_vector[1]==0:
        return np.array(start)
    value = distance / (sqrt(start_target_vector[0] ** 2 + start_target_vector[1] ** 2))
    return np.array([start[0] + start_target_vector[0] * value, start[1] + start_target_vector[1] * value])
