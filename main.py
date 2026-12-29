from simulator import Simulator 
from entities import Truck, Task
from graph import *
import matplotlib.pyplot as plt
import networkx as nx
import random
from router import Router


# first_graph = QuarryGraph(G, 'load', 1)
def generate_tasks(n=30, seed=42):
    random.seed(seed)
    tasks = []
    for i in range(n):
        id = i
        load_node = random.choice(['Погрузка_1', 'Погрузка_2'])
        unload_node = random.choice(['Разгрузка_1', 'Разгрузка_2'])
        priority = random.choice(range(1, 4))
        created_at = i * random.randint(1, 3)
        tasks.append(Task(id=i, load_node=load_node, unload_node=unload_node,
     created_at=created_at, priority=priority))
    return tasks

tasks = generate_tasks()

quarry = QuarryGraph()
trucks = [Truck(id=i, current_node='Погрузка_1') for i in range(3)]
#tasks = [Task(id=i, load_node='Погрузка_1', unload_node='Разгрузка_1', created_at=0) for i in range(10)]
router = Router(graph=quarry)
sim = Simulator(router=router, trucks=trucks, pending_tasks=tasks, completed_tasks=[])
sim.run(max_ticks=200)
print(len(sim.completed_tasks))
print(sim.current_tick)



# nx.draw(quarry, with_labels=True, node_color='red', node_size=2000, font_color='yellow', font_size=20, font_family='Times New Roman', edge_color='lightgrey', width=5, font_weight='bold')
# plt.show()

# tasks = id, load_node, unload_node, created_at: int,
# truck = id: int, current_node: int, status, route: list[int], busy_until: int, total_idle_ticks: int

# first_try = Simulator(first_graph, trucks, pending_tasks, completed_tasks, current_tick)
"""Создает QuarryGraph, 3–5 самосвалов на стартовых узлах и 10 случайных Task.

Запускает Simulator.run(max_ticks=200).

Печатает в консоль: tick, сколько задач выполнено, сколько в очереди и средний простой машин.

Критерий готовности Недели 1 (Definition of Done)
Твой скрипт запускается без ошибок, все 10 заданий доходят до completed_tasks, а при включенном логе видно что-то вроде:
[Tick 0] Truck 1 assigned Task 0 -> route [0, 3, 5]
[Tick 4] Truck 1 completed Task 0 (total time: 4)"""
