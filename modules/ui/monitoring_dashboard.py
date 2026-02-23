from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QPushButton, QTableWidget, QTableWidgetItem,
                             QGroupBox, QTextEdit)
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QFont
import datetime

class MonitoringDashboard(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.monitoring_active = False
        self.init_ui()
        
    def init_ui(self):
        layout = QVBoxLayout()
        
        # Title
        title = QLabel("Continuous Network Monitoring")
        title.setFont(QFont("Arial", 16, QFont.Bold))
        layout.addWidget(title)
        
        # Control Panel
        control_box = QGroupBox("Monitoring Controls")
        control_layout = QHBoxLayout()
        
        self.start_btn = QPushButton("Start Monitoring")
        self.start_btn.clicked.connect(self.toggle_monitoring)
        control_layout.addWidget(self.start_btn)
        
        self.status_label = QLabel("Status: Stopped")
        self.status_label.setStyleSheet("font-weight: bold;")
        control_layout.addWidget(self.status_label)
        
        control_box.setLayout(control_layout)
        layout.addWidget(control_box)
        
        # Statistics
        stats_box = QGroupBox("Real-time Statistics")
        stats_layout = QHBoxLayout()
        
        self.packets_label = QLabel("Packets: 0")
        stats_layout.addWidget(self.packets_label)
        
        self.devices_label = QLabel("Devices: 0")
        stats_layout.addWidget(self.devices_label)
        
        self.alerts_label = QLabel("Alerts: 0")
        self.alerts_label.setStyleSheet("color: red;")
        stats_layout.addWidget(self.alerts_label)
        
        stats_box.setLayout(stats_layout)
        layout.addWidget(stats_box)
        
        # Activity Log
        log_box = QGroupBox("Activity Log")
        log_layout = QVBoxLayout()
        
        self.activity_log = QTextEdit()
        self.activity_log.setReadOnly(True)
        self.activity_log.setMaximumHeight(200)
        log_layout.addWidget(self.activity_log)
        
        log_box.setLayout(log_layout)
        layout.addWidget(log_box)
        
        # Detected Devices
        devices_box = QGroupBox("Detected Devices")
        devices_layout = QVBoxLayout()
        
        self.devices_table = QTableWidget()
        self.devices_table.setColumnCount(4)
        self.devices_table.setHorizontalHeaderLabels(["MAC Address", "IP Address", "First Seen", "Status"])
        devices_layout.addWidget(self.devices_table)
        
        devices_box.setLayout(devices_layout)
        layout.addWidget(devices_box)
        
        self.setLayout(layout)
        
        # Timer for updates
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_monitoring)
        
    def toggle_monitoring(self):
        if not self.monitoring_active:
            self.start_monitoring()
        else:
            self.stop_monitoring()
    
    def start_monitoring(self):
        self.monitoring_active = True
        self.start_btn.setText("Stop Monitoring")
        self.status_label.setText("Status: Active")
        self.status_label.setStyleSheet("color: green; font-weight: bold;")
        
        self.log_activity("Monitoring started")
        self.timer.start(2000)  # Update every 2 seconds
    
    def stop_monitoring(self):
        self.monitoring_active = False
        self.start_btn.setText("Start Monitoring")
        self.status_label.setText("Status: Stopped")
        self.status_label.setStyleSheet("color: red; font-weight: bold;")
        
        self.log_activity("Monitoring stopped")
        self.timer.stop()
    
    def update_monitoring(self):
        # Simulate monitoring activity
        timestamp = datetime.datetime.now().strftime("%H:%M:%S")
        self.log_activity(f"[{timestamp}] Network scan completed")
    
    def log_activity(self, message):
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.activity_log.append(f"[{timestamp}] {message}")
