def classify_behavior(features, temporal, context, anomaly_score):
    """
    Classifies system behavior based on signals
    """

    resource_intensity = (
        features["cpu_avg"] +
        features["mem_avg"] +
        features["gpu_avg"]
    ) / 3

    persistence = temporal["cpu_persistence"]

    # Possible mining pattern
    if resource_intensity > 75 and persistence > 70 and not context["user_active"]:
        return "possible_cryptomining"

    # High compute workload
    if resource_intensity > 65 and context["process_type"] == "high_compute":
        return "high_compute_activity"

    # Suspicious anomaly
    if anomaly_score < -0.2:
        return "suspicious_behavior"

    # Background process
    if context["process_type"] == "background_process":
        return "background_activity"

    return "normal_behavior"