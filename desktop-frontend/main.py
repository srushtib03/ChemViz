import sys
import requests
import json
import os
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QPushButton, QFileDialog, QLabel, QFrame, QHBoxLayout, QMessageBox)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.backends.backend_qt5agg import NavigationToolbar2QT as NavigationToolbar
import matplotlib.pyplot as plt

# --- CONFIGURATION ---
API_URL = "http://127.0.0.1:8000/api"
AUTH = ('admin', 'admin123') 

# --- DARK THEME STYLING ---
STYLESHEET = """
QMainWindow { background-color: #0a192f; }
QLabel { color: #ccd6f6; font-family: 'Segoe UI', Arial; font-size: 14px; }
QPushButton {
    background-color: #64ffda; color: #0a192f;
    border-radius: 5px; padding: 12px; font-weight: bold; font-size: 14px;
}
QPushButton:hover { background-color: #00ff9d; }
QFrame { background-color: rgba(17, 34, 64, 0.7); border-radius: 10px; border: 1px solid rgba(100, 255, 218, 0.1); }
"""

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Chemical Visualizer Pro (Desktop)")
        self.setGeometry(100, 100, 1200, 800)
        self.setStyleSheet(STYLESHEET)

        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.layout = QVBoxLayout(self.central_widget)
        self.layout.setSpacing(20)
        self.layout.setContentsMargins(30, 30, 30, 30)

        # 1. Header
        header_layout = QHBoxLayout()
        title = QLabel("🧬 Chemical Analysis Lab (Desktop Twin)")
        title.setStyleSheet("font-size: 24px; color: #64ffda; font-weight: bold;")
        header_layout.addWidget(title)
        self.layout.addLayout(header_layout)

        # 2. Control Panel
        control_frame = QFrame()
        control_layout = QHBoxLayout(control_frame)
        
        self.upload_btn = QPushButton("📂 Upload CSV Sample")
        self.upload_btn.setCursor(Qt.PointingHandCursor)
        self.upload_btn.clicked.connect(self.upload_file)
        
        self.status_label = QLabel("Status: System Ready")
        self.status_label.setStyleSheet("color: #8892b0; font-style: italic;")
        
        control_layout.addWidget(self.upload_btn)
        control_layout.addWidget(self.status_label)
        control_layout.addStretch()
        self.layout.addWidget(control_frame)

        # 3. AI Insight Box
        self.insight_frame = QFrame()
        self.insight_frame.setStyleSheet("background-color: rgba(100, 255, 218, 0.05);")
        insight_layout = QVBoxLayout(self.insight_frame)
        
        self.insight_title = QLabel("✨ AI Analysis Insight")
        self.insight_title.setStyleSheet("color: #64ffda; font-weight: bold;")
        self.insight_text = QLabel("Upload a dataset to generate insights...")
        self.insight_text.setWordWrap(True)
        
        insight_layout.addWidget(self.insight_title)
        insight_layout.addWidget(self.insight_text)
        self.layout.addWidget(self.insight_frame)

        # 4. Charts Area
        self.figure = plt.figure(facecolor='#0a192f')
        self.canvas = FigureCanvas(self.figure)
        self.toolbar = NavigationToolbar(self.canvas, self)
        self.toolbar.setStyleSheet("background-color: #8892b0; color: black;")
        
        self.layout.addWidget(self.toolbar)
        self.layout.addWidget(self.canvas)

    def upload_file(self):
        file_path, _ = QFileDialog.getOpenFileName(self, "Open CSV", "", "CSV Files (*.csv)")
        
        if file_path:
            self.status_label.setText(f"Uploading {file_path.split('/')[-1]}...")
            self.status_label.setStyleSheet("color: #eebb00;") # Yellow loading
            
            try:
                with open(file_path, 'rb') as f:
                    response = requests.post(f"{API_URL}/upload/", files={'file': f}, auth=AUTH)
                
                if response.status_code == 200:
                    data = response.json()
                    self.update_dashboard(data)
                    # Cache for offline mode
                    with open("offline_cache.json", "w") as cache:
                        json.dump(data, cache)
                else:
                    self.show_error(f"Upload Failed: {response.status_code}\n{response.text}")
            
            except Exception as e:
                self.handle_connection_error()

    def update_dashboard(self, data):
        self.status_label.setText("Analysis Complete ✅")
        self.status_label.setStyleSheet("color: #00ff9d;")
        
        # Update AI Text
        self.insight_text.setText(data.get('ai_insight', 'No insight generated.'))
        
        # Update Charts
        self.figure.clear()
        
        # Chart 1: Bar Chart
        ax1 = self.figure.add_subplot(121)
        ax1.bar(['Pressure', 'Temp'], [data['avg_pressure'], data['avg_temp']], color=['#64ffda', '#f92672'])
        ax1.set_title("Average Metrics", color='white')
        ax1.tick_params(colors='#8892b0')
        ax1.spines['bottom'].set_color('#8892b0')
        ax1.spines['left'].set_color('#8892b0')
        ax1.set_facecolor('#0a192f')

        # Chart 2: Donut Chart
        ax2 = self.figure.add_subplot(122)
        labels = list(data['type_distribution'].keys())
        values = list(data['type_distribution'].values())
        wedges, texts, autotexts = ax2.pie(values, labels=labels, autopct='%1.1f%%', 
                                           colors=['#64ffda', '#f92672', '#00ff9d', '#8892b0'],
                                           textprops={'color':"#ccd6f6"})
        ax2.set_title("Equipment Types", color='white')
        
        # Make it a donut
        centre_circle = plt.Circle((0,0),0.70,fc='#0a192f')
        ax2.add_artist(centre_circle)

        self.canvas.draw()

    def handle_connection_error(self):
        # Try Offline Mode
        if os.path.exists("offline_cache.json"):
            self.status_label.setText("⚠️ Offline Mode: Loaded Last Session")
            self.status_label.setStyleSheet("color: #f92672;")
            with open("offline_cache.json", "r") as cache:
                data = json.load(cache)
            self.update_dashboard(data)
            QMessageBox.warning(self, "Connection Error", "Could not connect to Backend. Loaded last known data.")
        else:
            self.status_label.setText("Connection Failed ❌")
            self.status_label.setStyleSheet("color: #f92672;")
            QMessageBox.critical(self, "Error", "Backend is not running and no offline cache found.")

    def show_error(self, message):
        self.status_label.setText("Error Occurred ❌")
        self.status_label.setStyleSheet("color: #f92672;")
        QMessageBox.critical(self, "Error", message)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())