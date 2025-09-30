import pandas as pd
import xgboost as xgb
from sklearn.metrics import classification_report
import joblib

def train_xgboost(data_path):
    df = pd.read_csv(data_path)
    X = df[['pressure_kpa', 'vibration_g', 'flow_l_per_min', 'acoustic_db']]
    y = df['leak_flag']
    model = xgb.XGBClassifier(n_estimators=100, random_state=42, use_label_encoder=False, eval_metric='logloss')
    model.fit(X, y)
    y_pred = model.predict(X)
    print(classification_report(y, y_pred))
    joblib.dump(model, 'xgboost.pkl')
    print("XGBoost model saved to xgboost.pkl")

if __name__ == "__main__":
    train_xgboost("../../data/sensor_data_clean.csv")
