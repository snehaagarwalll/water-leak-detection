import pandas as pd
import numpy as np

def clean_and_align_data(filepath):
    df = pd.read_csv(filepath, parse_dates=['timestamp'])
    # Fill missing values
    df = df.fillna(method='ffill').fillna(method='bfill')
    # Standardize columns
    df.columns = [col.strip().lower().replace(' ', '_') for col in df.columns]
    # Time alignment (assuming regular intervals)
    df = df.sort_values('timestamp').reset_index(drop=True)
    return df

if __name__ == "__main__":
    df = clean_and_align_data("../data/sensor_data.csv")
    df.to_csv("../data/sensor_data_clean.csv", index=False)
    print("Cleaned and aligned data saved to ../data/sensor_data_clean.csv")
