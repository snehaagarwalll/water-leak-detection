import pandas as pd
import plotly.express as px

def show_dashboard(pred_path):
    df = pd.read_csv(pred_path)
    # Leak alerts
    alerts = df[df['leak_alert'] == 1]
    print("🚨 LEAK DETECTION SYSTEM RESULTS 🚨")
    print("="*50)
    print(f"Total data points analyzed: {len(df)}")
    print(f"Leak alerts detected: {len(alerts)}")
    print("="*50)
    
    if len(alerts) > 0:
        print("LEAK ALERTS:")
        for idx, row in alerts.iterrows():
            confidence_pct = row['leak_confidence'] * 100
            print(f"⚠️  Leak detected at {row['timestamp']}")
            print(f"   📍 Location: Segment {(idx // 10) + 1}")
            print(f"   📊 Confidence: {confidence_pct:.1f}%")
            print(f"   📈 Pressure: {row['pressure_kpa']:.1f} kPa")
            print(f"   🔊 Acoustic: {row['acoustic_db']:.1f} dB")
            print()
    else:
        print("✅ No leaks detected. System operating normally.")
    
    # Summary statistics
    print("SYSTEM SUMMARY:")
    print(f"Average confidence score: {df['leak_confidence'].mean()*100:.1f}%")
    print(f"Max confidence score: {df['leak_confidence'].max()*100:.1f}%")
    print(f"System status: {'🔴 ALERT' if len(alerts) > 0 else '🟢 NORMAL'}")

if __name__ == "__main__":
    show_dashboard("../../data/sensor_data_predictions.csv")
