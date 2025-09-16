def get_vehicle_data():
    return [
        {"junction": "J1", "vehicles": 20},
        {"junction": "J2", "vehicles": 35},
    ]

def get_signal_data():
    return [
        {"junction": "J1", "signal": "green"},
        {"junction": "J2", "signal": "red"},
    ]

def get_environment_metrics():
    return {
        "co2_savings": 12.5,  # kg
        "fuel_savings": 4.3   # liters
    }

def get_emergency_corridor_status():
    return {
        "active": True,
        "path": ["J1", "J2", "J3"]
    }
