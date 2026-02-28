import numpy as np

def compute_features(window_data):
    if not window_data:
        return None

    cpu_vals = [d["cpu"] for d in window_data]
    mem_vals = [d["memory"] for d in window_data]
    net_vals = [d["network"] for d in window_data]
    gpu_vals = [d["gpu"] for d in window_data]

    return {
        "cpu_avg": np.mean(cpu_vals),
        "cpu_std": np.std(cpu_vals),
        "mem_avg": np.mean(mem_vals),
        "net_avg": np.mean(net_vals),
        "gpu_avg": np.mean(gpu_vals)
    }