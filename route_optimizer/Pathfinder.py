import math
import random

IMPROVEMENT_DELTA = 0.0001
NUM_SEARCHES = 15
KNN = 4
DEPOT = 0

class Pathfinder:
    def __init__(self, cost_table):
        self.cost_table = cost_table
    
    def nearest_neighbor(self, k = 1):
        """ Greedy search traversing to the lowest cost node from any current node.
            Parameterized to select from the 'k' nearest options. """
        visited = set()
        visited.add(DEPOT)
        path_acc = [DEPOT]
        curr = DEPOT
        
        while (len(visited) < len(self.cost_table)):
            neighbors = []
            for i in range(len(self.cost_table)):
                if i in visited or self.cost_table[curr][i] is None:
                    continue
                else:
                    neighbors.append((self.cost_table[curr][i], i))
            
            if not neighbors:
                return None

            neighbors.sort()
            _, next_node = random.choice(neighbors[:k])
            visited.add(next_node)                
            curr = next_node
            path_acc.append(curr)
            
        if self.cost_table[curr][DEPOT] is None:
            return None

        path_acc.append(DEPOT)
        return path_acc

    def step_costs(self, path):
        """ For a given path, computes a list of the cost between each node. """
        if path is None:
            return None

        costs = []
        for i in range(len(path) - 1):
            start = path[i]
            end = path[i + 1]
            step = self.cost_table[start][end]
            if step is None:
                return None
            costs.append(step)
        return costs

    def total_path_cost(self, path):
        """ For a given path, computes the sum of the costs for each step along the path. """
        steps = self.step_costs(path)
        total = 0
        if steps is None:
            return None
        for i in range(len(steps)):
            total += steps[i]
        return total

    @staticmethod
    def two_opt_helper(path, start, end):
        """ Generates a neighbor based on the 2-opt definition. """
        pre = path[:start]
        mid = path[start:(end + 1)]
        mid.reverse()
        post = path[(end + 1):]
        return pre + mid + post

    def local_search(self):
        """ Beginning with a greedy / "nearest neighbor" candidate solution, performs iterative improvement 
            via local search with neighbors defined as 2-opt variations of the candidate. """
        best = None
        best_cost = math.inf

        for count in range(NUM_SEARCHES + 1):
            k = 1 if count == 0 else KNN
            candidate = self.nearest_neighbor(k)
            candidate_cost = self.total_path_cost(candidate)
            if candidate_cost is None:
                continue
            if count == 0:
                self.greedy_search_path = candidate

            improvement = math.inf
            while improvement > IMPROVEMENT_DELTA:
                improvement = 0
                for i in range(1, len(candidate) - 2):
                    for j in range(i + 1, len(candidate) - 1):
                        neighbor = self.two_opt_helper(candidate, i, j)
                        neighbor_cost = self.total_path_cost(neighbor)
                        
                        if neighbor_cost is not None and (candidate_cost - neighbor_cost) > IMPROVEMENT_DELTA:
                            improvement = candidate_cost - neighbor_cost
                            candidate = neighbor
                            candidate_cost = neighbor_cost
                            break

                    if improvement > 0:
                        break

            if count == 0:
                self.init_local_search_path = candidate
            if candidate_cost < best_cost:
                best = candidate
                best_cost = candidate_cost

        return best

