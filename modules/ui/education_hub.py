from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QTextBrowser, QListWidget, QGroupBox)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont

class EducationHubWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()
        
    def init_ui(self):
        layout = QHBoxLayout()
        
        # Topics List
        topics_box = QGroupBox("Security Topics")
        topics_layout = QVBoxLayout()
        
        self.topics_list = QListWidget()
        self.topics_list.addItems([
            "Wi-Fi Security Basics",
            "WPA2 vs WPA3",
            "Common Vulnerabilities",
            "Password Best Practices",
            "Network Encryption",
            "Handshake Attacks",
            "Evil Twin Attacks",
            "Deauthentication Attacks",
            "Securing Your Network",
            "Penetration Testing Ethics"
        ])
        self.topics_list.currentItemChanged.connect(self.display_content)
        topics_layout.addWidget(self.topics_list)
        
        topics_box.setLayout(topics_layout)
        layout.addWidget(topics_box, 1)
        
        # Content Display
        content_box = QGroupBox("Content")
        content_layout = QVBoxLayout()
        
        self.content_browser = QTextBrowser()
        self.content_browser.setOpenExternalLinks(True)
        content_layout.addWidget(self.content_browser)
        
        content_box.setLayout(content_layout)
        layout.addWidget(content_box, 2)
        
        self.setLayout(layout)
        
        # Display first topic
        self.topics_list.setCurrentRow(0)
        
    def display_content(self, current, previous):
        if not current:
            return
            
        topic = current.text()
        content = self.get_content(topic)
        self.content_browser.setHtml(content)
    
    def get_content(self, topic):
        contents = {
            "Wi-Fi Security Basics": """
                <h2>Wi-Fi Security Basics</h2>
                <p>Wi-Fi security is essential for protecting your network from unauthorized access.</p>
                <h3>Key Concepts:</h3>
                <ul>
                    <li><b>SSID:</b> Service Set Identifier - Your network name</li>
                    <li><b>Encryption:</b> Protects data transmitted over the network</li>
                    <li><b>Authentication:</b> Verifies user identity before granting access</li>
                </ul>
                <h3>Security Protocols:</h3>
                <ul>
                    <li>WEP (Deprecated - Insecure)</li>
                    <li>WPA (Legacy)</li>
                    <li>WPA2 (Current Standard)</li>
                    <li>WPA3 (Latest and Most Secure)</li>
                </ul>
            """,
            "WPA2 vs WPA3": """
                <h2>WPA2 vs WPA3</h2>
                <h3>WPA2 (Wi-Fi Protected Access 2):</h3>
                <ul>
                    <li>Released in 2004</li>
                    <li>Uses AES encryption</li>
                    <li>Vulnerable to KRACK attacks</li>
                    <li>Still widely used</li>
                </ul>
                <h3>WPA3 (Wi-Fi Protected Access 3):</h3>
                <ul>
                    <li>Released in 2018</li>
                    <li>Enhanced encryption (192-bit)</li>
                    <li>Protection against brute-force attacks</li>
                    <li>Forward secrecy</li>
                    <li>Easier IoT device configuration</li>
                </ul>
            """,
            "Common Vulnerabilities": """
                <h2>Common Wi-Fi Vulnerabilities</h2>
                <ul>
                    <li><b>Weak Passwords:</b> Easy to crack with dictionary attacks</li>
                    <li><b>WPS Enabled:</b> Can be exploited to gain access</li>
                    <li><b>Outdated Firmware:</b> Contains known security flaws</li>
                    <li><b>Default Credentials:</b> Router admin passwords unchanged</li>
                    <li><b>Open Networks:</b> No encryption at all</li>
                    <li><b>KRACK Attack:</b> Exploits WPA2 handshake</li>
                </ul>
            """,
            "Password Best Practices": """
                <h2>Password Best Practices</h2>
                <h3>Strong Password Requirements:</h3>
                <ul>
                    <li>Minimum 12 characters (16+ recommended)</li>
                    <li>Mix of uppercase and lowercase letters</li>
                    <li>Include numbers and special characters</li>
                    <li>Avoid dictionary words</li>
                    <li>Don't use personal information</li>
                    <li>Use unique passwords for each account</li>
                </ul>
                <h3>Password Management:</h3>
                <ul>
                    <li>Use a password manager</li>
                    <li>Enable two-factor authentication</li>
                    <li>Change passwords regularly</li>
                    <li>Never share passwords</li>
                </ul>
            """,
            "Securing Your Network": """
                <h2>How to Secure Your Wi-Fi Network</h2>
                <ol>
                    <li><b>Change Default Credentials:</b> Update router admin password</li>
                    <li><b>Use WPA3 or WPA2:</b> Enable strongest encryption available</li>
                    <li><b>Strong Wi-Fi Password:</b> Use complex passphrase</li>
                    <li><b>Disable WPS:</b> Turn off Wi-Fi Protected Setup</li>
                    <li><b>Update Firmware:</b> Keep router software current</li>
                    <li><b>Hide SSID:</b> Don't broadcast network name (optional)</li>
                    <li><b>Enable Firewall:</b> Use router's built-in firewall</li>
                    <li><b>MAC Filtering:</b> Whitelist authorized devices</li>
                    <li><b>Guest Network:</b> Separate network for visitors</li>
                    <li><b>Monitor Connected Devices:</b> Check for unauthorized access</li>
                </ol>
            """,
            "Penetration Testing Ethics": """
                <h2>Ethical Penetration Testing</h2>
                <h3>Legal and Ethical Guidelines:</h3>
                <ul>
                    <li><b>Authorization:</b> Always get written permission</li>
                    <li><b>Scope:</b> Stay within agreed boundaries</li>
                    <li><b>Confidentiality:</b> Protect discovered information</li>
                    <li><b>Reporting:</b> Document and report findings responsibly</li>
                    <li><b>No Harm:</b> Don't damage systems or data</li>
                </ul>
                <h3>Legal Consequences:</h3>
                <p>Unauthorized network testing can result in:</p>
                <ul>
                    <li>Criminal charges</li>
                    <li>Fines and penalties</li>
                    <li>Imprisonment</li>
                    <li>Civil lawsuits</li>
                </ul>
                <p><b>Remember:</b> This tool is for educational purposes only!</p>
            """
        }
        
        return contents.get(topic, "<h2>Content not available</h2>")
