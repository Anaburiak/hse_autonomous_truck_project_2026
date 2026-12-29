import matplotlib.pyplot as plt
import networkx as nx

class QuarryGraph:
    def __init__(self, type: tuple = ('load', 'unload', 'junction'), weight: int = 1):
        self.type = type
        self.weight = weight

        self.G = nx.Graph()

        self.build_default_map()

    def build_default_map(self):
        self.G.add_nodes_from([
                ("Погрузка_1", {"open_tasks":18, "active_tasks":0, "truck_load":'Light'}),
                ("Погрузка_2", {"open_tasks":7, "active_tasks":8, "truck_load":'Hard'}),
                ("Разгрузка_1", {"open_tasks":9, "active_tasks":3, "truck_load":'Light'}),
                ("Разгрузка_2", {"open_tasks":12, "active_tasks":3, "truck_load":'Light'}),
                ("Сегмент_1", {"active_tasks":4, "truck_load":'Medium'}),
                ("Сегмент_2", {"active_tasks":7, "truck_load":'Medium'}),
                ("Сегмент_3", {"active_tasks":2, "truck_load":'Light'}),
                ("Сегмент_4", {"active_tasks":6, "truck_load":'Medium'}),
                #("Сегмент_5", {"active_tasks":9, "truck_load":'Hard'}),
                ("Сегмент_6", {"active_tasks":1, "truck_load":'Light'}),
                ("Сегмент_7", {"active_tasks":1, "truck_load":'Light'}),
                ("Сегмент_8", {"active_tasks":1, "truck_load":'Light'})
                ])
        self.G.add_edges_from([
                ('Погрузка_1', 'Сегмент_2', {"weight":2}),
                ('Сегмент_2', 'Разгрузка_1', {"weight":2}),
                ('Разгрузка_1', 'Сегмент_4', {"weight":2}),
                ('Сегмент_4', 'Сегмент_3', {"weight":2}),
                ('Сегмент_3', 'Погрузка_1', {"weight":2}),
                ('Погрузка_1', 'Сегмент_1', {"weight":2}),
                ('Сегмент_1', 'Погрузка_2', {"weight":2}),
                ('Погрузка_2', 'Сегмент_7', {"weight":2}),
                ('Сегмент_7', 'Разгрузка_1', {"weight":2}),
                ('Разгрузка_1', 'Сегмент_6', {"weight":2}),
                ('Сегмент_6', 'Разгрузка_2', {"weight":2}),
                ('Разгрузка_2', 'Сегмент_8', {"weight":2}),
                ('Сегмент_8', 'Погрузка_2', {"weight":2})
                ])

    def get_shortest_path(self, start, end):
        return nx.shortest_path(self.G, start, end, weight='weight')

