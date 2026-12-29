from graph import QuarryGraph
from router import Router
from simulator import Simulator
from entities import Truck
from main import generate_tasks 
import pandas as pd


w1s = [0.0, 0.5, 1.0]
w2s = [0.0, 0.2, 0.5]
w3s = [0.5, 1.0, 2.0] 
w4s = [0.0, 0.3, 0.6]

train_seeds = range(4)
fix_n_trucks = 5
strategy = 'adaptive'

results = []

for w1 in w1s:
    for w2 in w2s:
        for w3 in w3s:
            for w4 in w4s:
                for seed in train_seeds:
                    quarry = QuarryGraph()
                    router = Router(graph=quarry)
                    trucks = [Truck(id=i, current_node='Погрузка_1') for i in range(fix_n_trucks)]
                    tasks = generate_tasks(n=30, seed=seed)
                    sim = Simulator(router=router, trucks=trucks, pending_tasks=tasks,
                                    completed_tasks=[], strategy=strategy, weights=(w1, w2, w3, w4))
                    sim.run(max_ticks=500)
                    avg_exec_time = []
                    avg_wait_time = []

                    for t in sim.completed_tasks:
                        avg_exec_time.append(t.completed_at - t.assigned_at)
                        avg_wait_time.append(t.assigned_at - t.created_at)
                        
                    makespan = sim.current_tick
                        
                    results.append({'n_trucks': fix_n_trucks,
                                'seed': seed,
                                'weights': (w1, w2, w3, w4),
                                'avg_exec_time': sum(avg_exec_time) / len(avg_exec_time) if len(avg_exec_time) else 0,
                                'avg_wait_time': sum(avg_wait_time) / len(avg_wait_time) if len(avg_wait_time) else 0,
                                'avg_last_tick': makespan,
                                })
                    
                    
df = pd.DataFrame(results)
df.to_csv('grid_search_results.csv', index=False)
summary = df.groupby('weights').mean(numeric_only=True)
print(summary.sort_values(by='avg_exec_time').head())


