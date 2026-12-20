from graph import QuarryGraph
from entities import Truck, Task, TruckStatus

class Simulator:
    def __init__(self, graph: QuarryGraph, trucks: list[Truck], pending_tasks: list[Task], completed_tasks: list[Task], current_tick: int = 0):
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
                print(f'[Tick {self.current_tick}] Truck {truck.id} assigned Task {truck.current_task.id} -> route {truck.route}')

    def run_tick(self):
        self.dispatch_tasks()
        for truck in self.trucks:
            completed = truck.step(self.current_tick)

            if truck.status == TruckStatus.TO_UNLOAD and not truck.route:
                truck.route = self.graph.get_shortest_path(
                    truck.current_node, truck.current_task.unload_node
                )

            if completed:
                truck.current_task.completed_at = self.current_tick
                self.completed_tasks.append(truck.current_task)
                current_id = truck.current_task.id
                print(
                    f'[Tick {self.current_tick}] Truck {truck.id} completed Task {current_id} '
                    f'(total time: {truck.current_task.completed_at - truck.current_task.assigned_at})'
                )
                truck.current_task = None
                truck.status = TruckStatus.IDLE

        self.current_tick += 1


    def run(self, max_ticks):
        while max_ticks:
            if not self.pending_tasks and all(t.status == TruckStatus.IDLE for t in self.trucks):
                break
            self.run_tick()
            max_ticks -= 1
