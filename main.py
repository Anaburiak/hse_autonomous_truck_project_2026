from simulator import *
from graph import *
import matplotlib.pyplot as plt
import networkx as nx

G = nx.Graph()
# first_graph = QuarryGraph(G, 'load', 1)
quarry = QuarryGraph(G)
trucks = [Truck(id=i, current_node='Погрузка_1') for i in range(3)]
tasks = [Task(id=i, load_node='Погрузка_1', unload_node='Разгрузка_1', created_at=0) for i in range(10)]
sim = Simulator(graph=quarry, trucks=trucks, pending_tasks=tasks, completed_tasks=[])
sim.run(max_ticks=200)
print(len(sim.completed_tasks))
print(sim.current_tick)
# nx.draw(quarry, with_labels=True, node_color='red', node_size=2000, font_color='yellow', font_size=20, font_family='Times New Roman', edge_color='lightgrey', width=5, font_weight='bold')
# plt.show()


"""В nx.draw(first_graph, ...) ты передала свой объект QuarryGraph, а networkx ждёт именно внутренний граф first_graph.G.

И чтобы main.py уже запускал симуляцию:

Создай quarry = QuarryGraph() и вызови quarry.build_default_map().

Создай список из 3 машин, например trucks = [Truck(id=i, current_node='Погрузка_1') for i in range(3)].

Создай список из 5–10 задач tasks = [Task(id=i, load_node='Погрузка_1', unload_node='Разгрузка_1', created_at=0) for i in range(10)].

Создай sim = Simulator(graph=quarry, trucks=trucks, pending_tasks=tasks, completed_tasks=[]) и вызови sim.run(max_ticks=200).

Выведи в консоль len(sim.completed_tasks) и sim.current_tick. (А nx.draw(quarry.G, ...) можно оставить в самом конце или вообще закомментировать, пока отлаживаешь логику.)"""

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
