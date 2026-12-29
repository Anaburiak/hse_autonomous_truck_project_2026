import networkx as nx
from graph import QuarryGraph
import heapq


class Router:
    def __init__(self, graph: QuarryGraph):
        self.graph = graph
        self.node_reservations: set[tuple[str, int]] = set()
        self.edge_reservations: set[tuple[str, str, int]] = set()
        self.distances = dict(nx.all_pairs_shortest_path_length(graph.G))

    def is_free(self, from_node, to_node, tick) -> bool:
        if (to_node, tick) not in self.node_reservations and (to_node, from_node, tick) not in self.edge_reservations:
            return True
        else:
            return False

    def reserve_path(self, path, start_tick):
        for i in range(len(path)):
            self.node_reservations.add((path[i], start_tick + i))
            if i < len(path) - 1: self.edge_reservations.add((path[i], path[i + 1], start_tick + i + 1))


    def find_path(self, from_node, to_node, start_tick):
        open_set = []
        heapq.heappush(open_set, (self.distances[from_node][to_node], 0, from_node, start_tick))
        came_from = {}
        visited = set()

        while open_set:
            f, g, u, t = heapq.heappop(open_set)
            if u == to_node:
                path = []
                while (u, t) in came_from:
                    path.append(u)
                    u, t = came_from[(u, t)]
                path.append(from_node)
                path.reverse()
                return path

            if (u, t) in visited:
                continue
            visited.add((u, t))

            if g > 100:
                continue

            next_t = t + 1
            neighbours = list(self.graph.G.neighbors(u))
            neighbours.append(u)
            for v in neighbours:
                if self.is_free(u, v, next_t) and (v, next_t) not in visited:
                    new_g = g + 1
                    h = self.distances[v][to_node]
                    if (v, next_t) not in came_from:
                        came_from[(v, next_t)] = (u, t)
                        heapq.heappush(open_set, (new_g + h, new_g, v, next_t))

        return []
