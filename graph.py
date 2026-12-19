import matplotlib.pyplot as plt
import networkx as nx

class QuarryGraph:
    def __init__(self, G, type: tuple = ('load', 'unload', 'junction'), weight: int = 1):
        self.G = G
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
                ("Сегмент_5", {"active_tasks":9, "truck_load":'Hard'}),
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
                ('Сегмент_7', 'Погрузка_1', {"weight":2}),
                ('Погрузка_1', 'Сегмент_6', {"weight":2}),
                ('Сегмент_6', 'Рагрузка_2', {"weight":2}),
                ('Рагрузка_2', 'Сегмент_8', {"weight":2}),
                ('Сегмент_8', 'Погрузка_2', {"weight":2})
                ])

    def get_shortest_path(self, start, end):
        return nx.shortest_path(self.G, start, end, weight='weight')


#active_tasks (num of trucks)
#how many tasks are being completing

#Truck_load (loading classification) depends on num of active_tasks (from 0 to num of active_tasks)
#0-3 Light
#4-7 Medium
#8-15 Hard
#15-18 Overload
# G.add_nodes_from([
#     ("Погрузка_1", {"open_tasks":18, "active_tasks":0, "truck_load":'Light'}),
#     ("Разгрузка_1", {"open_tasks":9, "active_tasks":3, "truck_load":'Light'}),
#     ("Дробилка_1", {"open_tasks":5, "active_tasks":7, "truck_load":'Medium'}),
#     ("Рагрузка_2", {"open_tasks":12, "active_tasks":3, "truck_load":'Light'}),
#     ("Погрузка_2", {"open_tasks":7, "active_tasks":8, "truck_load":'Hard'}),
#     ("Сегмент_1", {"active_tasks":4, "truck_load":'Medium'}),
#     ("Сегмент_2", {"active_tasks":7, "truck_load":'Medium'}),
#     ("Сегмент_3", {"active_tasks":2, "truck_load":'Light'}),
#     ("Сегмент_4", {"active_tasks":6, "truck_load":'Medium'}),
#     ("Сегмент_5", {"active_tasks":9, "truck_load":'Hard'}),
#     ("Сегмент_6", {"active_tasks":1, "truck_load":'Light'}),
#     ("Сегмент_7", {"active_tasks":1, "truck_load":'Light'}),
#     ("Сегмент_8", {"active_tasks":1, "truck_load":'Light'})
# ])

# #                       à Réaliser
# # dynamic вес - коэффициент загруженности дороги - кол-во самосвалов / кол-во самосвалов, назначенные задания
# # которых уже пролегают через эту дорогу

# #load length


# """- Создать не менее 10 узлов дорожной сети.
# - Соединить узлы дорогами.
# - Каждой дороге присвоить длину.
# - Определить отдельные узлы для погрузочной и разгрузочной станций.
# - Обеспечить возможность получать соседние узлы.
# - Обеспечить возможность находить длину дороги между двумя узлами"""
