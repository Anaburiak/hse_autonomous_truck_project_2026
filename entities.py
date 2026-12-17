


class Task:
    def __init__(self, id: int, load_node: int, unload_node: int, priority: int, 
                 created_at: int, assigned_at: int, completed_at: int):
        self.id = id
        self.load_node = load_node
        self.unload_node = unload_node
        self.priority = priority
        self.created_at = created_at
        self.assigned_at = assigned_at
        self.completed_at = completed_at

        priority = 1
        assigned_at = None
        completed_at = None

class Robot:
    def __init__(self, health: int, model: str, features: str):
        self.health = health
        self.model = model
        self.features = features
    
    def __str__(self):
        return f'Robot has {self.health} points of health, it is "{self.model}" model and its features are {self.features}'

    def start(self):
        print(f"The Robot's conditions are: health: {self.health}, features: {self.features}")

from enum import Enum

class TruckStatus(Enum):
    IDLE = "idle"
    TO_LOAD = "to_load"
    LOADING = "loading"
    TO_UNLOAD = "to_unload"
    UNLOADING = "unloading"

# Проверка доступности
if truck.status == TruckStatus.IDLE:
    assign_order(truck, order)

# Переход состояния
truck.status = TruckStatus.TO_LOAD