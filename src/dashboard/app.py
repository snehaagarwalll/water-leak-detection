from flask import Flask, render_template, jsonify
import pandas as pd
import json
import numpy as np

app = Flask(__name__)

@app.route('/')
def dashboard():
    return render_template('dashboard.html')

@app.route('/api/sensor-data')
def get_sensor_data():
    try:
        df = pd.read_csv('../../data/sensor_data_predictions.csv')
        
        # Convert timestamp to string for JSON serialization
        df['timestamp'] = pd.to_datetime(df['timestamp']).dt.strftime('%Y-%m-%d %H:%M:%S')
        
        data = {
            'timestamps': df['timestamp'].tolist(),
            'pressure': df['pressure_kpa'].tolist(),
            'vibration': df['vibration_g'].tolist(),
            'flow': df['flow_l_per_min'].tolist(),
            'acoustic': df['acoustic_db'].tolist(),
            'leak_confidence': df['leak_confidence'].tolist(),
            'leak_alerts': df['leak_alert'].tolist()
        }
        
        return jsonify(data)
    except Exception as e:
        return jsonify({'error': str(e)})

@app.route('/api/alerts')
def get_alerts():
    try:
        df = pd.read_csv('../../data/sensor_data_predictions.csv')
        alerts = df[df['leak_alert'] == 1]
        
        alert_list = []
        for idx, row in alerts.iterrows():
            alert_list.append({
                'timestamp': pd.to_datetime(row['timestamp']).strftime('%Y-%m-%d %H:%M:%S'),
                'confidence': round(row['leak_confidence'] * 100, 1),
                'pressure': round(row['pressure_kpa'], 1),
                'acoustic': round(row['acoustic_db'], 1),
                'segment': (idx // 10) + 1
            })
        
        return jsonify({
            'alerts': alert_list,
            'total_alerts': len(alert_list),
            'total_points': len(df)
        })
    except Exception as e:
        return jsonify({'error': str(e)})

@app.route('/api/stats')
def get_stats():
    try:
        df = pd.read_csv('../../data/sensor_data_predictions.csv')
        
        stats = {
            'total_points': len(df),
            'leak_alerts': int(df['leak_alert'].sum()),
            'avg_confidence': round(df['leak_confidence'].mean() * 100, 1),
            'max_confidence': round(df['leak_confidence'].max() * 100, 1),
            'avg_pressure': round(df['pressure_kpa'].mean(), 1),
            'avg_flow': round(df['flow_l_per_min'].mean(), 1)
        }
        
        return jsonify(stats)
    except Exception as e:
        return jsonify({'error': str(e)})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)