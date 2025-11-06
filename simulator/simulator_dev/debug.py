import random
import numpy as np


class AntColony:
    def __init__(self, distances, n_ants, n_iterations, evaporation_rate, alpha, beta, q0):
        self.distances = distances
        self.pheromones = np.ones(distances.shape) / len(distances)
        self.n_ants = n_ants
        self.n_iterations = n_iterations
        self.evaporation_rate = evaporation_rate
        self.alpha = alpha
        self.beta = beta
        self.q0 = q0

    def select_next_city(self, ant):
        unvisited = [city for city in range(len(self.distances)) if city not in ant['tabu']]
        if not unvisited:
            return None

        total_weights = sum([(self.pheromones[ant['current_city']][j] ** self.alpha) *
                             ((1.0 / self.distances[ant['current_city']][j]) ** self.beta)
                             for j in unvisited])

        probs = [(self.pheromones[ant['current_city']][j] ** self.alpha) *
                 ((1.0 / self.distances[ant['current_city']][j]) ** self.beta) / total_weights
                 for j in unvisited]

        selected_city = np.random.choice(unvisited, p=probs)
        return selected_city

    def solve(self):
        best_route = None
        best_distance = float('inf')

        for iteration in range(self.n_iterations):
            ants = [{'tabu': [random.randint(0, len(self.distances) - 1)], 'current_city': None, 'route_distance': 0}
                    for _ in range(self.n_ants)]

            for ant in ants:
                for _ in range(len(self.distances) - 1):  # we subtract 1 because one city is already in the tabu list
                    ant['current_city'] = ant['tabu'][-1]
                    next_city = self.select_next_city(ant)
                    if next_city is None:
                        break
                    ant['tabu'].append(next_city)
                    ant['route_distance'] += self.distances[ant['current_city']][next_city]

                ant['route_distance'] += self.distances[ant['tabu'][-1]][ant['tabu'][0]]  # return to starting city

                if ant['route_distance'] < best_distance:
                    best_distance = ant['route_distance']
                    best_route = ant['tabu']

            # Update pheromones
            self.pheromones *= (1 - self.evaporation_rate)
            for ant in ants:
                for i in range(len(ant['tabu']) - 1):
                    self.pheromones[ant['tabu'][i]][ant['tabu'][i + 1]] += 1.0 / ant['route_distance']

                self.pheromones[ant['tabu'][-1]][ant['tabu'][0]] += 1.0 / ant['route_distance']

        return best_route, best_distance


if __name__ == "__main__":
    distances = np.array([[0, 29, 20, 21],
                          [29, 0, 15, 17],
                          [20, 15, 0, 28],
                          [21, 17, 28, 0]])

    colony = AntColony(distances, 10, 100, 0.1, 1, 2, 0.5)
    best_route, best_distance = colony.solve()
    print(f"Best route: {best_route}")
    print(f"Best distance: {best_distance}")
