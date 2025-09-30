
# 🚰 Water Leak Detection System

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Flask](https://img.shields.io/badge/Flask-2.0+-green.svg)](https://flask.palletsprojects.com/)
[![TensorFlow](https://img.shields.io/badge/TensorFlow-2.0+-orange.svg)](https://tensorflow.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A comprehensive IoT-based water leak detection system using machine learning and deep learning models for municipal pipeline monitoring. Features real-time sensor data analysis, AI-powered leak detection, and an interactive web dashboard.

## 🌟 Features

### 🔧 Core Functionality
- **Sensor Data Simulation**: Realistic pressure, vibration, flow, and acoustic sensor data
- **Data Preprocessing**: Automated cleaning, alignment, and standardization
- **Multi-Model AI**: Classical ML (Random Forest, XGBoost) + Deep Learning (CNN, LSTM)
- **Sensor Fusion**: Combines predictions from multiple models for robust detection
- **Real-time Monitoring**: Continuous pipeline monitoring with instant alerts

### 🌐 Interactive Web Dashboard
- **📊 Real-time Charts**: Live sensor data visualization with Chart.js
- **🗺️ Pipeline Heatmap**: Visual leak location mapping with Plotly.js
- **🚨 Alert System**: Color-coded leak alerts with confidence scores
- **📱 Responsive Design**: Modern UI that works on all devices
- **⚡ Auto-refresh**: Real-time updates every 30 seconds

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Installation & Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/water-leak-detection.git
   cd water-leak-detection
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the complete system**
   ```bash
   # Windows
   .\start_dashboard.bat
   
   # Linux/Mac
   chmod +x start_dashboard.sh
   ./start_dashboard.sh
   ```

4. **Open the dashboard**
   Navigate to: **http://localhost:5000**

## 📋 Manual Step-by-Step Execution

### Step 1: Generate & Process Data
```bash
cd src
python data_simulation.py     # Generate simulated sensor data
python preprocessing.py       # Clean and align data
```

### Step 2: Train AI Models
```bash
cd models
python random_forest.py      # Train Random Forest classifier
python xgboost_model.py      # Train XGBoost classifier
python deep_models.py        # Train CNN and LSTM models
python sensor_fusion.py      # Combine all model predictions
```

### Step 3: Launch Dashboard
```bash
cd ../dashboard
python app.py               # Start Flask web server
```

Open your browser to: **http://localhost:5000**

## 🏗️ Project Structure

```
water-leak-detection/
├── 📁 data/                          # Sensor and prediction data
│   ├── sensor_data.csv               # Raw simulated sensor data
│   ├── sensor_data_clean.csv         # Preprocessed data
│   └── sensor_data_predictions.csv   # AI model predictions
├── 📁 src/                           # Source code
│   ├── data_simulation.py            # Sensor data generator
│   ├── preprocessing.py              # Data cleaning utilities
│   ├── 📁 models/                    # Machine learning models
│   │   ├── random_forest.py          # Random Forest classifier
│   │   ├── xgboost_model.py          # XGBoost classifier
│   │   ├── deep_models.py            # CNN & LSTM models
│   │   └── sensor_fusion.py          # Multi-model fusion
│   └── 📁 dashboard/                 # Web dashboard
│       ├── app.py                    # Flask backend
│       ├── 📁 templates/
│       │   └── dashboard.html        # Main dashboard page
│       └── 📁 static/
│           ├── 📁 css/
│           │   └── style.css         # Dashboard styling
│           └── 📁 js/
│               └── dashboard.js      # Interactive charts
├── 📁 notebooks/                     # Jupyter notebooks (optional)
├── requirements.txt                  # Python dependencies
├── start_dashboard.bat              # Windows startup script
├── start_dashboard.sh               # Linux/Mac startup script
└── README.md                        # This file
```

## 🔧 API Endpoints

The Flask backend provides the following REST API endpoints:

- `GET /` - Main dashboard page
- `GET /api/sensor-data` - Raw sensor data (JSON)
- `GET /api/alerts` - Leak alerts with details (JSON)  
- `GET /api/stats` - System statistics and metrics (JSON)

## 📊 Dashboard Features

### Real-time Monitoring
- **Sensor Data Charts**: Live line graphs showing pressure, flow, and acoustic readings
- **Confidence Indicators**: Color-coded leak confidence levels
- **Pipeline Heatmap**: Visual representation of leak locations across segments

### Alert System
- **Live Alerts Panel**: Real-time leak notifications
- **Confidence Scoring**: AI-powered confidence percentages
- **Location Mapping**: Precise pipeline segment identification

### Statistics Dashboard
- **System Overview**: Total data points and alerts
- **Performance Metrics**: Average confidence and sensor readings
- **Status Indicators**: Visual system health monitoring

## 🤖 Machine Learning Models

### Classical ML
- **Random Forest**: Ensemble learning for robust classification
- **XGBoost**: Gradient boosting for high-performance detection

### Deep Learning
- **CNN (Convolutional Neural Network)**: Spatial pattern recognition
- **LSTM (Long Short-Term Memory)**: Temporal sequence analysis

### Sensor Fusion
Combines predictions from all models using averaging ensemble method for improved accuracy and reliability.

## 📈 Expected Output

### Console Output
```
🚨 LEAK DETECTION SYSTEM RESULTS 🚨
==================================================
Total data points analyzed: 100
Leak alerts detected: 20
==================================================
LEAK ALERTS:
⚠️  Leak detected at 2025-09-30 10:10:00
   📍 Location: Segment 7
   📊 Confidence: 76.1%
   📈 Pressure: 186.8 kPa
   🔊 Acoustic: 66.0 dB
```

### Web Dashboard
- Interactive charts with real-time sensor data
- Color-coded leak alerts (🟢 Normal, 🟡 Medium Risk, 🔴 High Risk)
- Pipeline heatmap highlighting problem areas
- Live statistics and system status

## 🛠️ Technology Stack

### Backend
- **Python 3.8+**: Core programming language
- **Flask**: Web framework for REST API
- **Pandas & NumPy**: Data manipulation and analysis
- **Scikit-learn**: Classical machine learning
- **TensorFlow/Keras**: Deep learning models
- **XGBoost**: Gradient boosting framework

### Frontend
- **HTML5 & CSS3**: Modern web standards
- **JavaScript (ES6+)**: Interactive functionality
- **Chart.js**: Real-time data visualization
- **Plotly.js**: Advanced heatmap visualizations
- **Responsive Design**: Mobile-friendly interface

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🔮 Future Enhancements

- [ ] Real IoT sensor integration
- [ ] Cloud deployment (AWS/Azure)
- [ ] Mobile app for field technicians
- [ ] Historical data analysis
- [ ] Predictive maintenance scheduling
- [ ] Integration with GIS mapping systems

## 📞 Support

If you encounter any issues or have questions:

1. Check the [Issues](https://github.com/yourusername/water-leak-detection/issues) page
2. Create a new issue with detailed description
3. Provide error logs and system information

## 🎯 Use Cases

- **Municipal Water Departments**: Pipeline monitoring and maintenance
- **Industrial Facilities**: Process monitoring and leak detection
- **Research & Education**: IoT and AI learning projects
- **Smart City Initiatives**: Infrastructure monitoring systems

---

⭐ **Star this repository if you find it helpful!**

Made with ❤️ for water conservation and smart city initiatives.