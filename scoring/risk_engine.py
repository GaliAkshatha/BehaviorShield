def compute_risk(anomaly_score, temporal=None):
    # Base score from anomaly
    base = max(0, min(100, int((0.5 - anomaly_score) * 100)))

    temporal_bonus = 0

    # Add temporal intelligence if available
    if temporal:
        if temporal["cpu_persistence"] > 70:
            temporal_bonus += 10

        if temporal["high_load_ratio"] > 0.6:
            temporal_bonus += 15

        if temporal["cpu_trend"] > 0.5:
            temporal_bonus += 5

        if temporal["cpu_stability"] < 5:
            temporal_bonus += 5

    score = min(100, base + temporal_bonus)

    # Risk level classification
    if score > 75:
        level = "high"
    elif score > 45:
        level = "medium"
    else:
        level = "low"

    return score, level