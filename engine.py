from data.metric_collector import generate_metrics
from features.rolling_window import RollingWindow
from features.feature_engineering import compute_features
from models.anomaly_model import AnomalyModel
from scoring.risk_engine import compute_risk
from temporal.temporal_analyzer import analyze_temporal
from fusion.fusion_engine import fuse_signals
from storage.data_store import save_data, load_data
from context.context_engine import generate_context
from classification.behavior_classifier import classify_behavior

window = RollingWindow(size=30)
model = AnomalyModel()

training_data = load_data()

def run_pipeline():
    # Step 1 — Generate metric
    metric = generate_metrics()
    context = generate_context()
    window.add(metric)

    # Step 2 — Compute features
    features = compute_features(window.get_all())

    # Step 3 — Compute temporal patterns
    temporal_features = analyze_temporal(window.get_all())

    if features:
        feature_vector = [
            features["cpu_avg"],
            features["cpu_std"],
            features["mem_avg"],
            features["net_avg"],
            features["gpu_avg"]
        ]

        # ✅ ADD TO TRAINING DATA
        training_data.append(feature_vector)

        # ✅ SAVE DATA
        save_data(training_data)

        print("Training samples:", len(training_data))

        # Step 4 — Train model after enough samples
        if len(training_data) > 50 and not model.trained:
            print("Training model...")
            model.train(training_data)

        # Step 5 — Only predict when model trained AND temporal ready
        if model.trained and temporal_features:
            anomaly_score = model.predict(feature_vector)

            behavior = classify_behavior(
                features,
                temporal_features,
                context,
                anomaly_score
            )
            
            fusion_score = fuse_signals(
                anomaly_score,
                features,
                temporal_features,
                context
            )

            risk_score, level = compute_risk(anomaly_score, temporal_features)

            # Combine fusion + base risk
            risk_score = int((fusion_score + risk_score) / 2)

            return {
                "metric": metric,
                "features": features,
                "temporal": temporal_features,
                "context": context,
                "behavior": behavior,
                "fusion_score": fusion_score,
                "risk_score": risk_score,
                "level": level
            }

    # Default response during data collection
    return {
        "metric": metric,
        "status": "collecting data"
    }