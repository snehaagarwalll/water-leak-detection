import numpy as np
import pandas as pd
from datetime import datetime, timedelta

# Simulate sensor data for a pipeline segment
np.random.seed(42)
def simulate_data(num_points=100, leak_start=60, leak_duration=20):
    timestamps = [datetime(2025, 9, 30, 10, 0, 0) + timedelta(seconds=10*i) for i in range(num_points)]
    pressure = np.random.normal(250, 1, num_points)
    vibration = np.random.normal(0.005, 0.001, num_points)
    flow = np.random.normal(120, 1, num_points)
    acoustic = np.random.normal(45, 0.5, num_points)
    leak_flag = np.zeros(num_points)
    # Inject leak event
    for i in range(leak_start, leak_start+leak_duration):
        pressure[i] = np.random.normal(190, 2)
        vibration[i] = np.random.normal(0.13, 0.01)
        flow[i] = np.random.normal(138, 2)
        acoustic[i] = np.random.normal(66, 1)
        leak_flag[i] = 1
    df = pd.DataFrame({
        'timestamp': timestamps,
        'pressure_kPa': pressure,
        'vibration_g': vibration,
        'flow_L_per_min': flow,
        'acoustic_dB': acoustic,
        'leak_flag': leak_flag
    })
    return df

if __name__ == "__main__":
    df = simulate_data()
    df.to_csv("../data/sensor_data.csv", index=False)
    print("Simulated sensor data saved to ../data/sensor_data.csv")
