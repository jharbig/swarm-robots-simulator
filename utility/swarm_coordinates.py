import random
from math import sqrt


class SwarmCoordinates:
    @staticmethod
    def rectangle_swarm_empty_middle(x_length, y_length):
        res = []
        for x in range(x_length):
            res.append((x, 0))
        for y in range(1, y_length):
            res.append((x_length - 1, y))
        for x in range(x_length - 2, -1, -1):
            res.append((x, y_length - 1))
        for y in range(y_length - 2, 0, -1):
            res.append((0, y))
        return res

    @staticmethod
    def rectangle_swarm_filled(x_length, y_length, distance=1, translate_x=0, translate_y=0):
        res = []
        for x in range(x_length):
            for y in range(y_length):
                res.append((x*distance+translate_x, y*distance+translate_y))
        return res

    @staticmethod
    def random_swarm(x_max, y_max, n, viewing_range):
        """
        :return list with coordinates for Robots Random (connected and unique)
        """
        res = []
        start_x = random.randint(int(round(x_max * 1 / 3, 0)), round(x_max * 2 / 3, 0))
        start_y = random.randint(int(round(y_max * 1 / 3, 0)), round(y_max * 2 / 3, 0))
        res.append([start_x, start_y])
        while len(res) < n:
            neighbor = random.randint(0, len(res) - 1)
            rand = random.randint(0, 1)
            if rand == 0:
                if (
                    res[neighbor][0] + viewing_range < x_max
                    and res[neighbor][0] - viewing_range > 0
                ):
                    x = random.randint(
                        res[neighbor][0] - viewing_range,
                        res[neighbor][0] + viewing_range,
                    )
                elif res[neighbor][0] + viewing_range < x_max:
                    x = random.randint(
                        res[neighbor][0], res[neighbor][0] + viewing_range
                    )
                elif res[neighbor][0] - viewing_range > 0:
                    x = random.randint(
                        res[neighbor][0] - viewing_range, res[neighbor][0]
                    )
                else:
                    continue
                y = res[neighbor][1]
            else:
                if (
                    res[neighbor][1] + viewing_range < y_max
                    and res[neighbor][1] - viewing_range > 0
                ):
                    y = random.randint(
                        res[neighbor][1] - viewing_range,
                        res[neighbor][1] + viewing_range,
                    )
                elif res[neighbor][1] + viewing_range < y_max:
                    y = random.randint(
                        res[neighbor][1], res[neighbor][1] + viewing_range
                    )
                elif res[neighbor][1] - viewing_range > 0:
                    y = random.randint(
                        res[neighbor][1] - viewing_range + 1, res[neighbor][1]
                    )
                else:
                    continue
                x = res[neighbor][0]
            if neighbor != [x, y]:
                res.append([x, y])
            for j in range(len(res) - 1):
                for k in range(len(res) - 1):
                    if res[j] == res[k] and j != k:
                        res.pop(k)
                        break
        return res

    @staticmethod
    def random_swarm_not_connected(x_max, y_max, n):
        """
        :return list with coordinates for Robots Random (connected and unique)
        """
        res = []
        while len(res) < n:
            x = random.random() * x_max
            y = random.random() * y_max
            res.append([x, y])
        return res

    @staticmethod
    def random_swarm_line_with_collisions(x_max, y_max, n, viewing_range):
        """
        :return List with Coordinates for Robots in a Line (connected and unique)
        """

        res = []
        res.append([0, 0])
        while len(res) < n:
            x = res[len(res) - 1][0]
            y = res[len(res) - 1][1]
            rand = random.randint(0, 1)
            if rand == 0:
                if x + viewing_range < x_max:
                    distance = random.randint(1, viewing_range)
                    res.append([x + distance, y])
                else:
                    res.append([0, 0])
            if rand == 1:
                if y + viewing_range < y_max:
                    distance = random.randint(1, viewing_range)
                    res.append([x, y + distance])
                else:
                    res.append([0, 0])
        return res

    @staticmethod
    def check_distance(points, viewing_range):
        for i in range(len(points) - 1):
            for j in range(len(points) - 1):
                if i != j:
                    distance = sqrt(
                        (points[i][0] - points[j][0]) ** 2
                        + (points[i][1] - points[j][1]) ** 2
                    )
                    if abs(distance) <= viewing_range:
                        break
                    if j == len(points) - 1:
                        return False

        return True