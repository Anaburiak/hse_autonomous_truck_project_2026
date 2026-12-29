import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv('experiment_results.csv')
grouped = df.groupby(['n_trucks', 'strategy']).mean(numeric_only=True)
labels = {'last_tick': 'Общее время выполнения (тики)', 'avg_exec_time': "Среднее время выполнения (тики)", 
          'avg_wait_time': "Среднее время ожидания назначения задачи (тики)", 'avg_idle': "Среднее время простоя (тики)"}
for metric in ['last tick', 'avg_exec_time', 'avg_wait_time', 'avg_idle']:
    ax = grouped[metric].unstack().plot(kind='bar', rot=0)
    for container in ax.containers:
        ax.bar_label(container, fmt='%.1f', fontsize=6)
        for i in range(len(ax.containers[0])):
            group_bars = [container[i] for container in ax.containers]
            best_bar = min(group_bars, key=lambda bar: bar.get_height())
            best_bar.set_edgecolor('black')
            best_bar.set_linewidth(2)
            x = best_bar.get_x() + best_bar.get_width() / 2
            y = best_bar.get_height()
            ax.text(x, y * 1.045, '★', ha='center', va='bottom', fontsize=12, fontweight='bold')
    metric = metric.replace(' ', '_')
    plt.title(labels.get(metric))
    plt.xlabel('Количество самосвалов')
    plt.ylabel(labels.get(metric))
    plt.tight_layout()
    plt.savefig(f'{metric}.png')
    plt.close()

"""Сгруппировать данные по ['n_trucks', 'strategy'] и взять среднее (.mean(numeric_only=True)).

Построить 3 графика (подсказка: для сравнения стратегий при разном числе машин удобно использовать pivot или unstack() 
+ .plot(kind='bar')):

last tick (общее время работы парка);

avg_exec_time (среднее время выполнения задания);

avg_idle (средний простой машин).

Сохранить каждый в PNG через plt.savefig(...)."""