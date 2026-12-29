from dispatcher import choose_pair
from entities import Truck, Task, TruckStatus
from router import Router

class Simulator:
    def __init__(self, router: Router, trucks: list[Truck], pending_tasks: list[Task], completed_tasks: list[Task], 
                 current_tick: int = 0, verbose: bool = False, strategy: str = 'fifo', 
                 weights: tuple[float, float, float, float] = (0.5, 0.2, 0.3, 0.2)):
        self.router = router
        self.trucks = trucks
        self.pending_tasks = pending_tasks
        self.completed_tasks = completed_tasks
        self.current_tick = current_tick
        self.verbose = verbose
        self.strategy = strategy
        self.weights = weights

    def dispatch_tasks(self):
        while self.pending_tasks:
            idle_trucks = [t for t in self.trucks if t.status == TruckStatus.IDLE]
            if not idle_trucks:
                break
            available_tasks = [t for t in self.pending_tasks if t.created_at <= self.current_tick]
            if not available_tasks:
                break
            truck, task = choose_pair(
                idle_trucks, available_tasks, self.router, self.current_tick, self.strategy, self.weights
            )
            if truck is None or task is None:
                break
            self.pending_tasks.remove(task)
            route = self.router.find_path(truck.current_node, task.load_node, self.current_tick)
            self.router.reserve_path(route, self.current_tick)
            truck.assign_task(task, route, self.current_tick)
            if self.verbose:
                print(f'[Tick {self.current_tick}] Truck {truck.id} assigned Task {task.id} -> route {route}')
                
    def run_tick(self):
        """В Simulator.run_tick() проверяй: если truck.status in (TruckStatus.TO_LOAD, 
        TruckStatus.TO_UNLOAD) и not truck.route, значит find_path не нашёл путь — попробуй вызвать 
        find_path повторно на следующем тике (или увеличь лимит if g > 100: до 200)."""
        self.dispatch_tasks()
        for truck in self.trucks:
            completed = truck.step(self.current_tick)

            if truck.status == TruckStatus.TO_UNLOAD and not truck.route:
                truck.route = self.router.find_path(truck.current_node, truck.current_task.unload_node, self.current_tick)
                self.router.reserve_path(truck.route, self.current_tick)


            if truck.status == TruckStatus.TO_LOAD and not truck.route:
                truck.route = self.router.find_path(truck.current_node, truck.current_task.load_node, self.current_tick)
                self.router.reserve_path(truck.route, self.current_tick)

            if completed:
                truck.current_task.completed_at = self.current_tick
                self.completed_tasks.append(truck.current_task)
                current_id = truck.current_task.id
                if self.verbose: print(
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
