# 🖥️ System Resource Monitor & Log Analyzer

A Python-based system monitoring and log analysis tool that tracks real-time CPU, memory, and disk usage, stores system logs, and analyzes them to detect performance bottlenecks and anomalies. It also includes an alert system and Linux automation support using Bash scripts.

## 🚀 Features

- Real-time CPU, Memory, and Disk usage monitoring  
- Automatic logging of system metrics with timestamps  
- Alert system for high resource usage thresholds  
- Log analysis to detect spikes and anomalies  
- Linux automation using Bash scripting  
- Clean CLI output with color-coded alerts  

## 🧱 Project Structure

system_monitor/
│── monitor.py         # Main system monitoring script  
│── logger.py          # Logging utility  
│── analyzer.py        # Log analysis engine  
│── alerts.py          # Alert handling logic  
│── config.py          # Configuration (thresholds, interval)  
│── requirements.txt   # Dependencies  
│── run.sh             # Automation script  
│── logs/  
│   └── system.log     # Generated log file  

## ⚙️ Tech Stack

Python 3.x  
psutil (system monitoring)  
colorama (CLI coloring)  
Bash scripting (automation)  
Linux environment  

## 📦 Installation

git clone https://github.com/your-username/system-monitor.git  
cd system-monitor  
pip install -r requirements.txt  

## ▶️ Usage

Run system monitor:

python monitor.py  

Run log analyzer:

python analyzer.py  

Run full automation (Linux):

chmod +x run.sh  
./run.sh  

## ⚙️ Configuration

Edit config.py to adjust thresholds:

CPU_THRESHOLD = 80  
MEMORY_THRESHOLD = 80  
DISK_THRESHOLD = 90  
INTERVAL = 2  

## 🚨 Alert System

When usage exceeds threshold:

[ALERT] High CPU Usage: 92%  
[ALERT] High Memory Usage: 85%  

## 📊 Log Format

2026-04-23 12:10:10 - CPU=45, MEMORY=60, DISK=70  
2026-04-23 12:10:12 - CPU=88, MEMORY=75, DISK=80  

## 🔍 Log Analysis Output

Analyzing Logs...

CPU Spikes: 5  
Memory Spikes: 3  
Disk Spikes: 1  

## 🧠 Workflow

monitor.py collects system metrics using psutil  
logger.py stores logs into file  
alerts.py triggers warnings for threshold breach  
analyzer.py detects anomalies from logs  
run.sh automates full execution flow  

## 📈 Future Improvements

Web dashboard using Flask/FastAPI  
Graph visualization using Matplotlib/Grafana  
Cloud logging integration (AWS/GCP)  
Email/Telegram alerts  
Docker containerization  
Real-time WebSocket dashboard  

## 👨‍💻 Author

Deepak Kanesh  
Python Developer | Backend | AI Enthusiast  

## ⭐ Support

If you like this project, give it a star on GitHub ⭐