import pandas as pd
import joblib
import numpy as np

def sensor_fusion_predict(data_path):
    df = pd.read_csv(data_path)
    X = df[['pressure_kpa', 'vibration_g', 'flow_l_per_min', 'acoustic_db']]
    # Load models
    rf = joblib.load('random_forest.pkl')
    xgb_model = joblib.load('xgboost.pkl')
    # For deep models, use scaler
    scaler = joblib.load('scaler.pkl')
    from tensorflow.keras.models import load_model
    cnn = load_model('cnn_model.h5')
    lstm = load_model('lstm_model.h5')
    X_scaled = scaler.transform(X)
    X_cnn = X_scaled.reshape((X_scaled.shape[0], X_scaled.shape[1], 1))
    X_lstm = X_scaled.reshape((X_scaled.shape[0], 1, X_scaled.shape[1]))
    # Get predictions
    preds_rf = rf.predict_proba(X)[:,1]
    preds_xgb = xgb_model.predict_proba(X)[:,1]
    preds_cnn = cnn.predict(X_cnn).flatten()
    preds_lstm = lstm.predict(X_lstm).flatten()
    # Fusion: average
    fusion = np.mean([preds_rf, preds_xgb, preds_cnn, preds_lstm], axis=0)
    df['leak_confidence'] = fusion
    df['leak_alert'] = (fusion > 0.5).astype(int)
    df.to_csv('../../data/sensor_data_predictions.csv', index=False)
    print("Sensor fusion predictions saved to ../../data/sensor_data_predictions.csv")

if __name__ == "__main__":
    sensor_fusion_predict("../../data/sensor_data_clean.csv")
