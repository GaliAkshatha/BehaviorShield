def fuse_signals(anomaly_score, features, temporal, context):
    score = 0

    # Anomaly contribution
    anomaly_component = max(0, (0.5 - anomaly_score) * 100)
    score += anomaly_component * 0.4

    # Temporal persistence
    if temporal["cpu_persistence"] > 70:
        score += 15

    score += temporal["high_load_ratio"] * 20

    # Stability
    if temporal["cpu_stability"] < 5:
        score += 10

    # Resource intensity
    resource_intensity = (
        features["cpu_avg"] +
        features["mem_avg"] +
        features["gpu_avg"]
    ) / 3

    if resource_intensity > 70:
        score += 15

    # 🧠 Context reasoning
    if not context["user_active"] and resource_intensity > 60:
        score += 10

    if context["process_type"] == "background_process" and resource_intensity > 65:
        score += 10

    return min(100, int(score))