import random

def generate_context():
    """
    Simulates contextual signals
    """

    user_active = random.choice([True, False])

    process_type = random.choice([
        "idle",
        "normal_workload",
        "high_compute",
        "background_process"
    ])

    time_of_day = random.choice([
        "morning",
        "afternoon",
        "night"
    ])

    return {
        "user_active": user_active,
        "process_type": process_type,
        "time_of_day": time_of_day
    }