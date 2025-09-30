import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
import joblib

def train_random_forest(data_path):
    df = pd.read_csv(data_path)
    X = df[['pressure_kpa', 'vibration_g', 'flow_l_per_min', 'acoustic_db']]
    y = df['leak_flag']
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X, y)
    y_pred = model.predict(X)
    print(classification_report(y, y_pred))
    joblib.dump(model, 'random_forest.pkl')
    print("Random Forest model saved to random_forest.pkl")

if __name__ == "__main__":
    train_random_forest("../../data/sensor_data_clean.csv")
