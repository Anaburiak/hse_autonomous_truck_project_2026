from graph import QuarryGraph
from entities import Truck, Task, TruckStatus

class Simulator:
    def __init__(self, graph: QuarryGraph = QuarryGraph, trucks: Truck = Truck, pending_tasks: Task = Task, completed_tasks: Task = Task, current_tick: int = 0):
        self.graph = graph
        self.trucks = trucks
        self.pending_tasks = pending_tasks
        self.completed_tasks = completed_tasks
        self.current_tick = current_tick

    def dispatch_tasks(self):
        for truck in self.trucks:
            if truck.status == TruckStatus.IDLE:
                if not self.pending_tasks: break
                new_task = self.pending_tasks.pop(0)
                route = self.graph.get_shortest_path(truck.current_node, new_task.load_node)
                truck.assign_task(new_task, route, self.current_tick)

    def run_tick(self):
        self.dispatch_tasks()
        for truck in self.trucks:
            if truck.step(self.current_tick):
                if truck.status == TruckStatus.TO_UNLOAD:
                    truck.route = self.graph.get_shortest_path(truck.current_node, truck.current_task.unload_node)
                elif truck.status == TruckStatus.TO_LOAD:
                    truck.route = self.graph.get_shortest_path(truck.current_node, truck.current_task.load_node)
                else:
                    truck.current_task.completed_at = self.current_tick
                    self.completed_tasks.append(truck.current_task)
                    truck.current_task = None
                    truck.status = TruckStatus.IDLE
        self.current_tick += 1

    def run(self, max_ticks):
        while max_ticks:
            self.run_tick()
            max_ticks -= 1
            if not self.pending_tasks:
                break
