#!/bin/bash

# Water Leak Detection System Startup Script (Linux/Mac)

echo "🚰 Starting Water Leak Detection System..."
echo "==========================================="
echo

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

# Check if pip is installed
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip3 is not installed. Please install pip."
    exit 1
fi

echo "✅ Python and pip found"
echo

# Install dependencies
echo "📦 Installing dependencies..."
pip3 install -r requirements.txt
echo

# Create data directory if it doesn't exist
mkdir -p data

# Generate sensor data
echo "🔧 Generating sensor data..."
cd src
python3 data_simulation.py

# Preprocess data
echo "⚙️  Preprocessing data..."
python3 preprocessing.py

# Train models
echo "🤖 Training machine learning models..."
cd models
python3 random_forest.py
python3 xgboost_model.py
python3 deep_models.py
python3 sensor_fusion.py

# Start dashboard
echo "🌐 Starting web dashboard..."
cd ../dashboard
echo
echo "🎉 Dashboard will be available at: http://localhost:5000"
echo "📊 Open your browser and navigate to the URL above"
echo
python3 app.py