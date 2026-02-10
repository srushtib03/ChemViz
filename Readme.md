# 🧪 ChemViz AI - Industrial Analytics Platform

**A Full-Stack Hybrid Application for real-time chemical equipment monitoring, AI-driven risk analysis, and cross-platform visualization.**

![Project Banner](https://via.placeholder.com/1000x400?text=ChemViz+AI+Dashboard+Preview) 
*(Replace this link with a screenshot of your dashboard later)*

## 🚀 Project Overview
ChemViz AI is designed to bridge the gap between raw sensor data and actionable engineering insights. Unlike standard visualization tools, it uses a **Smart Logic Engine** to detect physics violations, calculate equipment health scores, and predict failure risks before they happen.

It operates as a **Hybrid Ecosystem**:
1.  **Web Dashboard (React):** For central control, deep analytics, and management reporting.
2.  **Desktop Twin (PyQt5):** For offline, local-first analysis in remote industrial environments.

## ⚡ Key Features

### 🧠 Smart Analysis Engine
- **AI-Driven Insights:** Automatically generates human-readable risk assessments (e.g., *"CRITICAL: 5 units at risk based on pressure thresholds"*).
- **Physics Validation:** Detects sensor anomalies (e.g., negative pressure readings) to ensure data integrity.
- **Root Cause Detection:** Identifies the *primary cause* of equipment stress (Pressure vs. Temperature deviation).

### 📊 Advanced Visualization
- **Correlation Scatter Plots:** visualizes the pressure-temperature relationship to identify high-stress outliers.
- **Equipment Health Matrix:** A detailed, color-coded table showing the health status (0-100%) of every unit.
- **Glassmorphism UI:** Modern, dark-mode interface designed for high-contrast industrial environments.

## 🛠️ Tech Stack

| Component | Technologies |
|-----------|--------------|
| **Backend** | Python, Django REST Framework, Pandas, NumPy, ReportLab |
| **Web Frontend** | React.js, Chart.js, Framer Motion, Axios |
| **Desktop Frontend** | Python, PyQt5, Matplotlib, Requests |
| **Database** | SQLite3 (Dev) / PostgreSQL (Prod ready) |

---

## 💻 Installation & Setup

### Prerequisites
- Python 3.8+
- Node.js & npm

### 1. Backend Setup (The Brain)
```bash
cd backend
# Install dependencies
pip install -r requirements.txt
# Initialize Database
python manage.py migrate
# Create Admin User (for uploading)
python manage.py createsuperuser
# Run Server
python manage.py runserver