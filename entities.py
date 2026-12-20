from enum import Enum

class TruckStatus(Enum):
    IDLE = "idle"
    TO_LOAD = "to_load"
    LOADING = "loading"
    TO_UNLOAD = "to_unload"
    UNLOADING = "unloading"


class Task:
    def __init__(self, id: int, load_node: str, unload_node: str, created_at: int,
             priority: int = 1, assigned_at: int | None = None, completed_at: int | None = None):
        self.id = id
        self.load_node = load_node
        self.unload_node = unload_node
        self.priority = priority
        self.created_at = created_at
        self.assigned_at = assigned_at
        self.completed_at = completed_at

    def __str__(self):
        return f'Task id is {self.id}, its load node is {self.load_node}, its unload node is {self.unload_node}, \
        it was created at {self.created_at}, its priority is {self.priority}, it was assigned at {self.assigned_at}, and completed at {self.completed_at}'


class Truck:
    def __init__(self, id: int, current_node: str, status: TruckStatus = TruckStatus.IDLE, current_task: Task | None = None,
                 route: list[str] | None = None, busy_until: int = 0, total_idle_ticks: int = 0):
        self.id = id
        self.current_node = current_node
        self.status = status
        self.current_task = current_task
        self.route = route if route is not None else []
        self.busy_until = busy_until
        self.total_idle_ticks = total_idle_ticks

    def __str__(self):
        return f'Truck id is {self.id}, its current node is {self.current_node}, its status is {self.status}, \
        its current task is {self.current_task}, its route is {self.route}, it will be busy until {self.busy_until}, and its total idle ticks {self.total_idle_ticks}'

    def assign_task(self, task, route, current_tick):
        self.status = TruckStatus.TO_LOAD
        self.current_task = task
        if route is None:
            self.route = []
        else:
            self.route = route
        task.assigned_at = current_tick


    def step(self, current_tick):
        if self.status == TruckStatus.IDLE:
            self.total_idle_ticks += 1
        elif self.status == TruckStatus.TO_LOAD:
            if self.route:
                self.current_node = self.route.pop(0)
                if not self.route:
                    self.status = TruckStatus.LOADING
                    self.busy_until = current_tick + 2
        elif self.status == TruckStatus.LOADING:
            if current_tick >= self.busy_until:
                self.status = TruckStatus.TO_UNLOAD
        elif self.status == TruckStatus.TO_UNLOAD:
            if self.route:
                self.current_node = self.route.pop(0)
                if not self.route:
                    self.status = TruckStatus.UNLOADING
                    self.busy_until = current_tick + 2
        elif self.status == TruckStatus.UNLOADING:
            if current_tick >= self.busy_until:
                self.status = TruckStatus.IDLE
                return True
        return False
