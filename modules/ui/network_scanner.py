from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton, 
                             QTableWidget, QTableWidgetItem, QLabel, QProgressBar,
                             QGroupBox, QMessageBox)
from PyQt5.QtCore import Qt, QThread, pyqtSignal
import pywifi
from pywifi import const

class ScanThread(QThread):
    scan_complete = pyqtSignal(list)
    
    def run(self):
        try:
            wifi = pywifi.PyWiFi()
            iface = wifi.interfaces()[0]
            iface.scan()
            import time
            time.sleep(2)
            results = iface.scan_results()
            
            networks = []
            for network in results:
                networks.append({
                    'ssid': network.ssid,
                    'signal': network.signal,
                    'auth': self.get_auth_type(network.akm[0] if network.akm else None)
                })
            self.scan_complete.emit(networks)
        except Exception as e:
            self.scan_complete.emit([])
    
    def get_auth_type(self, akm):
        if akm == const.AKM_TYPE_WPA2PSK:
            return "WPA2-PSK"
        elif akm == const.AKM_TYPE_WPAPSK:
            return "WPA-PSK"
        elif akm == const.AKM_TYPE_NONE:
            return "Open"
        else:
            return "Unknown"

class NetworkScannerWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()
        
    def init_ui(self):
        layout = QVBoxLayout()
        
        # Title
        title = QLabel("Network Scanner")
        title.setStyleSheet("font-size: 16px; font-weight: bold;")
        layout.addWidget(title)
        
        # Control Panel
        control_box = QGroupBox("Scan Controls")
        control_layout = QHBoxLayout()
        
        self.scan_btn = QPushButton("Start Scan")
        self.scan_btn.clicked.connect(self.start_scan)
        control_layout.addWidget(self.scan_btn)
        
        self.refresh_btn = QPushButton("Refresh")
        self.refresh_btn.clicked.connect(self.start_scan)
        control_layout.addWidget(self.refresh_btn)
        
        control_box.setLayout(control_layout)
        layout.addWidget(control_box)
        
        # Progress Bar
        self.progress = QProgressBar()
        self.progress.setVisible(False)
        layout.addWidget(self.progress)
        
        # Results Table
        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["SSID", "Signal Strength", "Security", "Status"])
        self.table.horizontalHeader().setStretchLastSection(True)
        layout.addWidget(self.table)
        
        # Status Label
        self.status_label = QLabel("Ready to scan")
        layout.addWidget(self.status_label)
        
        self.setLayout(layout)
        
    def start_scan(self):
        try:
            self.scan_btn.setEnabled(False)
            self.progress.setVisible(True)
            self.progress.setRange(0, 0)
            self.status_label.setText("Scanning for networks...")
            
            self.scan_thread = ScanThread()
            self.scan_thread.scan_complete.connect(self.display_results)
            self.scan_thread.start()
        except Exception as e:
            QMessageBox.warning(self, "Error", f"Failed to start scan: {str(e)}")
            self.scan_btn.setEnabled(True)
            self.progress.setVisible(False)
    
    def display_results(self, networks):
        self.table.setRowCount(len(networks))
        
        for i, network in enumerate(networks):
            self.table.setItem(i, 0, QTableWidgetItem(network['ssid']))
            self.table.setItem(i, 1, QTableWidgetItem(f"{network['signal']} dBm"))
            self.table.setItem(i, 2, QTableWidgetItem(network['auth']))
            
            status = "Secure" if network['auth'] != "Open" else "Vulnerable"
            status_item = QTableWidgetItem(status)
            if status == "Vulnerable":
                status_item.setForeground(Qt.red)
            self.table.setItem(i, 3, status_item)
        
        self.scan_btn.setEnabled(True)
        self.progress.setVisible(False)
        self.status_label.setText(f"Found {len(networks)} networks")
