@echo off
echo 🚰 Starting Water Leak Detection System...
echo ===========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed. Please install Python 3.8 or higher.
    pause
    exit /b 1
)

echo ✅ Python found
echo.

REM Install dependencies
echo 📦 Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo ❌ Failed to install dependencies
    pause
    exit /b 1
)
echo.

REM Create data directory if it doesn't exist
if not exist "data" mkdir data

REM Generate sensor data
echo 🔧 Generating sensor data...
cd src
python data_simulation.py
if errorlevel 1 (
    echo ❌ Failed to generate sensor data
    pause
    exit /b 1
)

REM Preprocess data
echo ⚙️  Preprocessing data...
python preprocessing.py
if errorlevel 1 (
    echo ❌ Failed to preprocess data
    pause
    exit /b 1
)

REM Train models
echo 🤖 Training machine learning models...
cd models
python random_forest.py
if errorlevel 1 (
    echo ❌ Failed to train Random Forest model
    pause
    exit /b 1
)

python xgboost_model.py
if errorlevel 1 (
    echo ❌ Failed to train XGBoost model
    pause
    exit /b 1
)

python deep_models.py
if errorlevel 1 (
    echo ❌ Failed to train deep learning models
    pause
    exit /b 1
)

python sensor_fusion.py
if errorlevel 1 (
    echo ❌ Failed to run sensor fusion
    pause
    exit /b 1
)

REM Start dashboard
echo 🌐 Starting web dashboard...
cd ../dashboard
echo.
echo 🎉 Dashboard will be available at: http://localhost:5000
echo 📊 Open your browser and navigate to the URL above
echo.
python app.py
pause