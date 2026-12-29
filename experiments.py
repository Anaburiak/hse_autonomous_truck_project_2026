from graph import QuarryGraph
from router import Router
from simulator import Simulator
from entities import Truck
from main import generate_tasks 
import pandas as pd

results = []
strategies = ['fifo', 'nearest', 'wait_priority', 'adaptive']
truck_counts = [3, 5, 8]
seeds = range(5, 15)  # 10 разных случайных сценариев


#best_weights = (1.0, 0.0, 0.5, 0.0)
#best_weights = (0.5, 0.0, 0.5, 0.0)
#best_weights = (0.5, 0.0, 2.0, 0.0)
best_weights = (0.5, 0.0, 1.0, 0.0)
#best_weights = (1.0, 0.0, 2.0, 0.0)

for n_trucks in truck_counts:
    for seed in seeds:
        for strategy in strategies:
            quarry = QuarryGraph()
            router = Router(graph=quarry)
            trucks = [Truck(id=i, current_node='Погрузка_1') for i in range(n_trucks)]
            tasks = generate_tasks(n=30, seed=seed)
            sim = Simulator(router=router, trucks=trucks, pending_tasks=tasks,
                            completed_tasks=[], strategy=strategy, weights=best_weights)
            sim.run(max_ticks=500)
            avg_exec_time = []
            avg_wait_time = []
            avg_idle = []

            for t in sim.completed_tasks:
                avg_exec_time.append(t.completed_at - t.assigned_at)
                avg_wait_time.append(t.assigned_at - t.created_at)
            makespan = sim.current_tick
            for tr in sim.trucks:
                avg_idle.append(tr.total_idle_ticks)
                
            results.append({'n_trucks': n_trucks,
                    'seed': seed,
                    'strategy': strategy,
                    'avg_exec_time': sum(avg_exec_time) / len(avg_exec_time) if len(avg_exec_time) else 0,
                    'avg_wait_time': sum(avg_wait_time) / len(avg_wait_time) if len(avg_wait_time) else 0,
                    'last tick': makespan,
                    'avg_idle': sum(avg_idle) / len(avg_idle) if len(avg_idle) else 0
                    })

df = pd.DataFrame(results)
df.to_csv('experiment_results.csv', index=False)
print(df.groupby(['n_trucks', 'strategy']).mean(numeric_only=True))

