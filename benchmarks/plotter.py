import time
import sys
import matplotlib.pyplot as plt
from typing import Callable, List, Dict, Any

def measure_metrics(operation_func: Callable, inputs: List[Any]) -> Dict[str, List[float]]:
    """Measures execution time and memory size for a list of inputs."""
    times = []
    spaces = []
    
    for item in inputs:
        # Measure Space Complexity (Object size in bytes)
        spaces.append(sys.getsizeof(item))
        
        # Measure Time Complexity
        start_time = time.perf_counter()
        operation_func(item)
        end_time = time.perf_counter()
        
        times.append((end_time - start_time) * 1000) # Convert to milliseconds
        
    return {"time": times, "space": spaces}

def plot_complexity(
    sizes: List[int], 
    metrics: Dict[str, List[float]], 
    ds_name: str, 
    op_name: str, 
    filename: str
):
    """Generates and saves a dual-axis complexity plot."""
    fig, ax1 = plt.subplots(figsize=(10, 5))

    # Time Axis
    color = 'tab:red'
    ax1.set_xlabel('Input Size (N)')
    ax1.set_ylabel('Execution Time (ms)', color=color)
    ax1.plot(sizes, metrics["time"], color=color, marker='o', label='Time (ms)')
    ax1.tick_params(axis='y', labelcolor=color)

    # Space Axis
    ax2 = ax1.twinx()
    color = 'tab:blue'
    ax2.set_ylabel('Memory Footprint (Bytes)', color=color)
    ax2.plot(sizes, metrics["space"], color=color, marker='s', linestyle='--', label='Space (Bytes)')
    ax2.tick_params(axis='y', labelcolor=color)

    plt.title(f'{ds_name} - {op_name} Complexity Analysis')
    fig.tight_layout()
    plt.savefig(filename, dpi=300)
    plt.close()