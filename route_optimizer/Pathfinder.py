import math

MAX_ITERATIONS = 10000
IMPROVEMENT_DELTA = 0.0001

class Pathfinder:
    def __init__(self, cost_table):
        self.cost_table = cost_table
    
    def nearest_neighbor(self, depot = 0):
        """ Greedy search traversing to the lowest cost node from any current node. """
        visited = set()
        visited.add(depot)
        path_acc = [depot]
        curr = depot
        
        while (len(visited) < len(self.cost_table)):
            min_cost = math.inf
            next_node = None
            for i in range(len(self.cost_table)):
                if i in visited or self.cost_table[curr][i] is None:
                    continue
                else:
                    if self.cost_table[curr][i] < min_cost:
                        min_cost = self.cost_table[curr][i]
                        next_node = i
            
            if next_node is None:
                return None

            visited.add(next_node)                
            curr = next_node
            path_acc.append(curr)
            
        if self.cost_table[curr][depot] is None:
            return None

        path_acc.append(depot)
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
        candidate = self.nearest_neighbor()
        if candidate is None:
            return None
        shortest_path_cost = self.total_path_cost(candidate)
        if shortest_path_cost is None:
            return None
        
        iterations = 0
        improvement = math.inf
        while improvement > IMPROVEMENT_DELTA and iterations < MAX_ITERATIONS:
            improvement = 0
            for i in range(1, len(candidate) - 2):
                for j in range(i + 1, len(candidate) - 1):
                    neighbor = self.two_opt_helper(candidate, i, j)
                    neighbor_cost = self.total_path_cost(neighbor)
                    
                    if neighbor_cost is None:
                        continue
                    if shortest_path_cost - neighbor_cost > IMPROVEMENT_DELTA:
                        iterations += 1
                        candidate = neighbor
                        improvement = shortest_path_cost - neighbor_cost
                        shortest_path_cost = neighbor_cost
                        break

                if improvement > 0:
                    break
        return candidate

