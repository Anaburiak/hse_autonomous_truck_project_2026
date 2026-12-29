from entities import *
from router import Router

def choose_pair(idle_trucks: list[Truck], pending_tasks: list[Task],
                router: Router, current_tick: int, strategy: str = 'fifo', weights: tuple[float, float, float, float] = (0.5, 0.2, 0.3, 0.2)):
    if not idle_trucks or not pending_tasks:
        return None, None
    match strategy:
        case 'fifo':
            return idle_trucks[0], pending_tasks[0]

        case 'nearest':
            best_truck, best_task = None, None
            min_distance = float('inf')
            for truck in idle_trucks:
                for task in pending_tasks:
                    distance = router.distances[truck.current_node][task.load_node]
                    if distance < min_distance:
                        min_distance = distance
                        best_truck, best_task = truck, task
            return best_truck, best_task

        case 'wait_priority':
            best_task = max(pending_tasks, key=lambda t: current_tick - t.created_at)
            best_truck = max(idle_trucks, key=lambda tr: tr.total_idle_ticks)
            return best_truck, best_task

        case 'adaptive':
            w1, w2, w3, w4 = weights
            best_score = float('-inf')
            best_truck, best_task = None, None
            for truck in idle_trucks:
                for task in pending_tasks:
                    distance = router.distances[truck.current_node][task.load_node]
                    congestion = sum(
                        1 for node, t in router.node_reservations
                        if node == task.load_node and current_tick <= t <= current_tick + 10
                    )
                    score = (
                        w1 * task.priority
                        + w2 * truck.total_idle_ticks
                        - w3 * distance
                        - w4 * congestion
                    )
                    if score > best_score:
                        best_score = score
                        best_truck, best_task = truck, task
            return best_truck, best_task

    return idle_trucks[0], pending_tasks[0]
