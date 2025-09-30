// Global variables for charts
let sensorChart, confidenceChart;
let sensorData = null;

// Initialize dashboard when page loads
document.addEventListener('DOMContentLoaded', function() {
    initializeDashboard();
    loadData();
    
    // Refresh data every 30 seconds
    setInterval(loadData, 30000);
});

async function initializeDashboard() {
    try {
        // Initialize charts
        initializeSensorChart();
        initializeConfidenceChart();
        
        console.log('Dashboard initialized successfully');
    } catch (error) {
        console.error('Error initializing dashboard:', error);
    }
}

async function loadData() {
    try {
        // Load sensor data
        const sensorResponse = await fetch('/api/sensor-data');
        sensorData = await sensorResponse.json();
        
        // Load alerts
        const alertsResponse = await fetch('/api/alerts');
        const alertsData = await alertsResponse.json();
        
        // Load stats
        const statsResponse = await fetch('/api/stats');
        const statsData = await statsResponse.json();
        
        // Update UI
        updateCharts();
        updateAlerts(alertsData);
        updateStats(statsData);
        updateHeatmap();
        
    } catch (error) {
        console.error('Error loading data:', error);
    }
}

function initializeSensorChart() {
    const ctx = document.getElementById('sensorChart').getContext('2d');
    
    sensorChart = new Chart(ctx, {
        type: 'line',
        data: {
            labels: [],
            datasets: [
                {
                    label: 'Pressure (kPa)',
                    data: [],
                    borderColor: '#4299e1',
                    backgroundColor: 'rgba(66, 153, 225, 0.1)',
                    tension: 0.4,
                    fill: true
                },
                {
                    label: 'Flow (L/min)',
                    data: [],
                    borderColor: '#48bb78',
                    backgroundColor: 'rgba(72, 187, 120, 0.1)',
                    tension: 0.4,
                    fill: true
                },
                {
                    label: 'Acoustic (dB)',
                    data: [],
                    borderColor: '#ed8936',
                    backgroundColor: 'rgba(237, 137, 54, 0.1)',
                    tension: 0.4,
                    fill: true
                }
            ]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            interaction: {
                intersect: false,
                mode: 'index'
            },
            plugins: {
                legend: {
                    display: true,
                    position: 'top'
                }
            },
            scales: {
                x: {
                    display: true,
                    title: {
                        display: true,
                        text: 'Time'
                    }
                },
                y: {
                    display: true,
                    title: {
                        display: true,
                        text: 'Sensor Values'
                    }
                }
            }
        }
    });
}

function initializeConfidenceChart() {
    const ctx = document.getElementById('confidenceChart').getContext('2d');
    
    confidenceChart = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: [],
            datasets: [{
                label: 'Leak Confidence (%)',
                data: [],
                backgroundColor: function(context) {
                    const value = context.parsed.y;
                    if (value > 50) return 'rgba(220, 38, 38, 0.8)';
                    if (value > 25) return 'rgba(245, 158, 11, 0.8)';
                    return 'rgba(34, 197, 94, 0.8)';
                },
                borderColor: function(context) {
                    const value = context.parsed.y;
                    if (value > 50) return 'rgba(220, 38, 38, 1)';
                    if (value > 25) return 'rgba(245, 158, 11, 1)';
                    return 'rgba(34, 197, 94, 1)';
                },
                borderWidth: 1
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    display: false
                }
            },
            scales: {
                x: {
                    display: true,
                    title: {
                        display: true,
                        text: 'Time'
                    }
                },
                y: {
                    display: true,
                    title: {
                        display: true,
                        text: 'Confidence %'
                    },
                    min: 0,
                    max: 100
                }
            }
        }
    });
}

function updateCharts() {
    if (!sensorData) return;
    
    // Update sensor chart
    const timeLabels = sensorData.timestamps.map(ts => 
        new Date(ts).toLocaleTimeString()
    );
    
    sensorChart.data.labels = timeLabels;
    sensorChart.data.datasets[0].data = sensorData.pressure;
    sensorChart.data.datasets[1].data = sensorData.flow;
    sensorChart.data.datasets[2].data = sensorData.acoustic;
    sensorChart.update();
    
    // Update confidence chart
    const confidencePercentage = sensorData.leak_confidence.map(c => c * 100);
    confidenceChart.data.labels = timeLabels;
    confidenceChart.data.datasets[0].data = confidencePercentage;
    confidenceChart.update();
}

function updateHeatmap() {
    if (!sensorData) return;
    
    // Create heatmap data
    const segments = [];
    const confidenceValues = [];
    
    for (let i = 0; i < sensorData.timestamps.length; i++) {
        const segment = Math.floor(i / 10) + 1;
        const confidence = sensorData.leak_confidence[i] * 100;
        
        segments.push(segment);
        confidenceValues.push(confidence);
    }
    
    const heatmapData = [{
        z: [confidenceValues],
        x: segments,
        type: 'heatmap',
        colorscale: [
            [0, 'rgb(34, 197, 94)'],    // Green for low confidence
            [0.5, 'rgb(245, 158, 11)'],  // Yellow for medium confidence
            [1, 'rgb(220, 38, 38)']      // Red for high confidence
        ],
        showscale: true,
        colorbar: {
            title: 'Leak Confidence %'
        }
    }];
    
    const layout = {
        title: '',
        xaxis: {
            title: 'Pipeline Segment',
            dtick: 1
        },
        yaxis: {
            title: 'Time Period',
            showticklabels: false
        },
        margin: { t: 0, r: 50, b: 50, l: 50 }
    };
    
    Plotly.newPlot('heatmapChart', heatmapData, layout, {responsive: true});
}

function updateAlerts(alertsData) {
    const container = document.getElementById('alerts-container');
    
    if (alertsData.alerts.length === 0) {
        container.innerHTML = '<p style="text-align: center; color: #718096;">No recent alerts</p>';
        return;
    }
    
    container.innerHTML = alertsData.alerts.map(alert => `
        <div class="alert-item">
            <div class="alert-header">
                <span class="alert-time">
                    <i class="fas fa-clock"></i> ${alert.timestamp}
                </span>
                <span class="confidence-badge">${alert.confidence}%</span>
            </div>
            <div class="alert-details">
                <div class="alert-detail">
                    <i class="fas fa-map-marker-alt"></i>
                    Segment ${alert.segment}
                </div>
                <div class="alert-detail">
                    <i class="fas fa-tachometer-alt"></i>
                    ${alert.pressure} kPa
                </div>
                <div class="alert-detail">
                    <i class="fas fa-volume-up"></i>
                    ${alert.acoustic} dB
                </div>
            </div>
        </div>
    `).join('');
}

function updateStats(statsData) {
    document.getElementById('total-points').textContent = statsData.total_points;
    document.getElementById('leak-alerts').textContent = statsData.leak_alerts;
    document.getElementById('avg-confidence').textContent = `${statsData.avg_confidence}%`;
    document.getElementById('avg-pressure').textContent = statsData.avg_pressure;
    
    // Update system status
    const statusElement = document.getElementById('system-status');
    if (statsData.leak_alerts > 0) {
        statusElement.textContent = '🔴 ALERT';
        statusElement.style.background = 'linear-gradient(45deg, #ff6b6b, #ee5a52)';
    } else {
        statusElement.textContent = '🟢 NORMAL';
        statusElement.style.background = 'linear-gradient(45deg, #4ecdc4, #3dd5c0)';
    }
}