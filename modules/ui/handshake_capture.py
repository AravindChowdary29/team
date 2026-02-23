from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QLabel, QTextBrowser, 
                             QPushButton, QGroupBox, QMessageBox)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont

class HandshakeCaptureWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()
        
    def init_ui(self):
        layout = QVBoxLayout()
        
        # Title
        title = QLabel("WPA/WPA2 Handshake Capture Guide")
        title.setFont(QFont("Arial", 16, QFont.Bold))
        layout.addWidget(title)
        
        # Warning
        warning = QLabel("⚠ EDUCATIONAL PURPOSES ONLY - Requires Authorization ⚠")
        warning.setStyleSheet("color: red; font-weight: bold; font-size: 14px;")
        warning.setAlignment(Qt.AlignCenter)
        layout.addWidget(warning)
        
        # Content
        content_box = QGroupBox("Handshake Capture Process")
        content_layout = QVBoxLayout()
        
        self.content = QTextBrowser()
        self.content.setHtml("""
            <h2>What is a WPA Handshake?</h2>
            <p>A WPA handshake is a four-way authentication process between a client and access point.</p>
            
            <h3>The 4-Way Handshake Process:</h3>
            <ol>
                <li><b>AP → Client:</b> Access Point sends ANonce (random number)</li>
                <li><b>Client → AP:</b> Client sends SNonce and MIC</li>
                <li><b>AP → Client:</b> AP sends GTK (Group Temporal Key)</li>
                <li><b>Client → AP:</b> Client acknowledges receipt</li>
            </ol>
            
            <h3>Capture Methods (Educational):</h3>
            <h4>1. Passive Capture:</h4>
            <ul>
                <li>Monitor mode on wireless adapter</li>
                <li>Wait for client to connect naturally</li>
                <li>Capture packets during authentication</li>
            </ul>
            
            <h4>2. Active Capture (Deauthentication):</h4>
            <ul>
                <li>Send deauth packets to force reconnection</li>
                <li>Capture handshake during reconnection</li>
                <li><b>Note:</b> This is illegal without authorization!</li>
            </ul>
            
            <h3>Tools Used:</h3>
            <ul>
                <li><b>Aircrack-ng Suite:</b> Industry standard tools</li>
                <li><b>Wireshark:</b> Packet analysis</li>
                <li><b>Hashcat:</b> Password cracking</li>
            </ul>
            
            <h3>Required Hardware:</h3>
            <ul>
                <li>Wireless adapter with monitor mode support</li>
                <li>Compatible chipset (Atheros, Ralink, etc.)</li>
            </ul>
            
            <h3>Legal Considerations:</h3>
            <p style="color: red;"><b>WARNING:</b> Capturing handshakes from networks you don't own is illegal!</p>
            <ul>
                <li>Only test on your own networks</li>
                <li>Get written permission for penetration testing</li>
                <li>Understand local laws and regulations</li>
            </ul>
            
            <h3>Defense Against Handshake Capture:</h3>
            <ul>
                <li>Use WPA3 (resistant to offline attacks)</li>
                <li>Strong, complex passwords (16+ characters)</li>
                <li>Disable WPS</li>
                <li>Monitor for deauthentication attacks</li>
                <li>Use 802.11w (Management Frame Protection)</li>
            </ul>
        """)
        content_layout.addWidget(self.content)
        
        # Disclaimer Button
        disclaimer_btn = QPushButton("View Legal Disclaimer")
        disclaimer_btn.clicked.connect(self.show_disclaimer)
        content_layout.addWidget(disclaimer_btn)
        
        content_box.setLayout(content_layout)
        layout.addWidget(content_box)
        
        self.setLayout(layout)
    
    def show_disclaimer(self):
        QMessageBox.warning(
            self,
            "Legal Disclaimer",
            "IMPORTANT LEGAL NOTICE:\n\n"
            "Capturing WPA handshakes from networks you do not own or have "
            "explicit permission to test is ILLEGAL and may result in:\n\n"
            "• Criminal prosecution\n"
            "• Fines and penalties\n"
            "• Imprisonment\n"
            "• Civil lawsuits\n\n"
            "This information is provided for EDUCATIONAL PURPOSES ONLY.\n\n"
            "Always:\n"
            "• Get written authorization\n"
            "• Only test your own networks\n"
            "• Follow all applicable laws\n"
            "• Act ethically and responsibly"
        )
