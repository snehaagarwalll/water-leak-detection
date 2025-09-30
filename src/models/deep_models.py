import pandas as pd
import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Conv1D, Flatten, LSTM, Dropout
from sklearn.preprocessing import MinMaxScaler
from sklearn.metrics import classification_report
import joblib

def train_cnn_lstm(data_path):
    df = pd.read_csv(data_path)
    X = df[['pressure_kpa', 'vibration_g', 'flow_l_per_min', 'acoustic_db']].values
    y = df['leak_flag'].values
    scaler = MinMaxScaler()
    X_scaled = scaler.fit_transform(X)
    X_cnn = X_scaled.reshape((X_scaled.shape[0], X_scaled.shape[1], 1))
    # CNN model
    cnn = Sequential([
        Conv1D(16, 2, activation='relu', input_shape=(4,1)),
        Flatten(),
        Dense(16, activation='relu'),
        Dense(1, activation='sigmoid')
    ])
    cnn.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
    cnn.fit(X_cnn, y, epochs=10, verbose=0)
    # LSTM model
    X_lstm = X_scaled.reshape((X_scaled.shape[0], 1, X_scaled.shape[1]))
    lstm = Sequential([
        LSTM(16, input_shape=(1,4)),
        Dropout(0.2),
        Dense(1, activation='sigmoid')
    ])
    lstm.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
    lstm.fit(X_lstm, y, epochs=10, verbose=0)
    # Evaluate
    y_pred_cnn = (cnn.predict(X_cnn) > 0.5).astype(int)
    y_pred_lstm = (lstm.predict(X_lstm) > 0.5).astype(int)
    print("CNN Classification Report:")
    print(classification_report(y, y_pred_cnn))
    print("LSTM Classification Report:")
    print(classification_report(y, y_pred_lstm))
    cnn.save('cnn_model.h5')
    lstm.save('lstm_model.h5')
    joblib.dump(scaler, 'scaler.pkl')
    print("CNN, LSTM models and scaler saved.")

if __name__ == "__main__":
    train_cnn_lstm("../../data/sensor_data_clean.csv")
