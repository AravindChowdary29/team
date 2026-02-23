from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QGroupBox, QPushButton, QGridLayout)
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QFont
import datetime

class DashboardWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()
        
    def init_ui(self):
        layout = QVBoxLayout()
        
        # Title
        title = QLabel("Wi-Fi Security Assessment Dashboard")
        title.setFont(QFont("Arial", 18, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        
        # Statistics Grid
        stats_layout = QGridLayout()
        
        # Network Stats
        network_box = self.create_stat_box("Networks Scanned", "0", "#3498db")
        stats_layout.addWidget(network_box, 0, 0)
        
        # Security Stats
        security_box = self.create_stat_box("Security Issues", "0", "#e74c3c")
        stats_layout.addWidget(security_box, 0, 1)
        
        # Password Stats
        password_box = self.create_stat_box("Passwords Analyzed", "0", "#2ecc71")
        stats_layout.addWidget(password_box, 1, 0)
        
        # Reports Stats
        reports_box = self.create_stat_box("Reports Generated", "0", "#f39c12")
        stats_layout.addWidget(reports_box, 1, 1)
        
        layout.addLayout(stats_layout)
        
        # Quick Actions
        actions_box = QGroupBox("Quick Actions")
        actions_layout = QHBoxLayout()
        
        scan_btn = QPushButton("Start Network Scan")
        scan_btn.setMinimumHeight(40)
        actions_layout.addWidget(scan_btn)
        
        analyze_btn = QPushButton("Analyze Password")
        analyze_btn.setMinimumHeight(40)
        actions_layout.addWidget(analyze_btn)
        
        report_btn = QPushButton("Generate Report")
        report_btn.setMinimumHeight(40)
        actions_layout.addWidget(report_btn)
        
        actions_box.setLayout(actions_layout)
        layout.addWidget(actions_box)
        
        # System Info
        info_label = QLabel(f"System Time: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        info_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(info_label)
        
        layout.addStretch()
        self.setLayout(layout)
        
    def create_stat_box(self, title, value, color):
        box = QGroupBox()
        box.setStyleSheet(f"QGroupBox {{ border: 2px solid {color}; border-radius: 5px; margin-top: 10px; }}")
        layout = QVBoxLayout()
        
        title_label = QLabel(title)
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setFont(QFont("Arial", 10))
        
        value_label = QLabel(value)
        value_label.setAlignment(Qt.AlignCenter)
        value_label.setFont(QFont("Arial", 24, QFont.Bold))
        value_label.setStyleSheet(f"color: {color};")
        
        layout.addWidget(title_label)
        layout.addWidget(value_label)
        box.setLayout(layout)
        
        return box
