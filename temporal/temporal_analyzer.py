import numpy as np

def analyze_temporal(window_data):
    if len(window_data) < 5:
        return None

    cpu_vals = [d["cpu"] for d in window_data]

    # Trend (slope)
    trend = np.polyfit(range(len(cpu_vals)), cpu_vals, 1)[0]

    # Stability
    stability = np.std(cpu_vals)

    # Persistence
    persistence = np.mean(cpu_vals[-5:])

    # High load ratio
    high_load_ratio = sum(v > 75 for v in cpu_vals) / len(cpu_vals)

    return {
        "cpu_trend": trend,
        "cpu_stability": stability,
        "cpu_persistence": persistence,
        "high_load_ratio": high_load_ratio
    }