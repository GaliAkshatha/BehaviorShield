import random
import time

def generate_metrics():
    return {
        "cpu": random.uniform(10, 95),
        "memory": random.uniform(20, 90),
        "network": random.uniform(1, 25),
        "gpu": random.uniform(5, 85),
        "timestamp": time.time()
    }