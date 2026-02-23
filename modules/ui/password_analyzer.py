from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QLineEdit, QPushButton, QTextEdit, QGroupBox,
                             QProgressBar)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
import re
import string
import secrets

class PasswordAnalyzerWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()
        
    def init_ui(self):
        layout = QVBoxLayout()
        
        # Title
        title = QLabel("Password Strength Analyzer")
        title.setFont(QFont("Arial", 16, QFont.Bold))
        layout.addWidget(title)
        
        # Input Section
        input_box = QGroupBox("Enter Password to Analyze")
        input_layout = QVBoxLayout()
        
        self.password_input = QLineEdit()
        self.password_input.setEchoMode(QLineEdit.Password)
        self.password_input.setPlaceholderText("Enter password...")
        self.password_input.textChanged.connect(self.analyze_password)
        input_layout.addWidget(self.password_input)
        
        show_btn = QPushButton("Show/Hide Password")
        show_btn.clicked.connect(self.toggle_password_visibility)
        input_layout.addWidget(show_btn)
        
        input_box.setLayout(input_layout)
        layout.addWidget(input_box)
        
        # Strength Indicator
        strength_box = QGroupBox("Password Strength")
        strength_layout = QVBoxLayout()
        
        self.strength_label = QLabel("Strength: Not Analyzed")
        self.strength_label.setFont(QFont("Arial", 12, QFont.Bold))
        strength_layout.addWidget(self.strength_label)
        
        self.strength_bar = QProgressBar()
        self.strength_bar.setMaximum(100)
        strength_layout.addWidget(self.strength_bar)
        
        strength_box.setLayout(strength_layout)
        layout.addWidget(strength_box)
        
        # Analysis Results
        results_box = QGroupBox("Analysis Results")
        results_layout = QVBoxLayout()
        
        self.results_text = QTextEdit()
        self.results_text.setReadOnly(True)
        self.results_text.setMaximumHeight(200)
        results_layout.addWidget(self.results_text)
        
        results_box.setLayout(results_layout)
        layout.addWidget(results_box)
        
        # Password Generator
        gen_box = QGroupBox("Password Generator")
        gen_layout = QHBoxLayout()
        
        gen_btn = QPushButton("Generate Strong Password")
        gen_btn.clicked.connect(self.generate_password)
        gen_layout.addWidget(gen_btn)
        
        self.generated_password = QLineEdit()
        self.generated_password.setReadOnly(True)
        gen_layout.addWidget(self.generated_password)
        
        gen_box.setLayout(gen_layout)
        layout.addWidget(gen_box)
        
        layout.addStretch()
        self.setLayout(layout)
        
    def toggle_password_visibility(self):
        if self.password_input.echoMode() == QLineEdit.Password:
            self.password_input.setEchoMode(QLineEdit.Normal)
        else:
            self.password_input.setEchoMode(QLineEdit.Password)
    
    def analyze_password(self):
        password = self.password_input.text()
        
        if not password:
            self.strength_label.setText("Strength: Not Analyzed")
            self.strength_bar.setValue(0)
            self.results_text.clear()
            return
        
        score = 0
        feedback = []
        
        # Length check
        length = len(password)
        if length >= 12:
            score += 25
            feedback.append("✓ Good length (12+ characters)")
        elif length >= 8:
            score += 15
            feedback.append("⚠ Acceptable length (8-11 characters)")
        else:
            feedback.append("✗ Too short (less than 8 characters)")
        
        # Character variety
        if re.search(r'[a-z]', password):
            score += 15
            feedback.append("✓ Contains lowercase letters")
        else:
            feedback.append("✗ Missing lowercase letters")
            
        if re.search(r'[A-Z]', password):
            score += 15
            feedback.append("✓ Contains uppercase letters")
        else:
            feedback.append("✗ Missing uppercase letters")
            
        if re.search(r'\d', password):
            score += 15
            feedback.append("✓ Contains numbers")
        else:
            feedback.append("✗ Missing numbers")
            
        if re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
            score += 20
            feedback.append("✓ Contains special characters")
        else:
            feedback.append("✗ Missing special characters")
        
        # Common patterns
        if re.search(r'(012|123|234|345|456|567|678|789|890)', password):
            score -= 10
            feedback.append("⚠ Contains sequential numbers")
            
        if re.search(r'(abc|bcd|cde|def|efg|fgh|ghi|hij|ijk|jkl|klm|lmn|mno|nop|opq|pqr|qrs|rst|stu|tuv|uvw|vwx|wxy|xyz)', password.lower()):
            score -= 10
            feedback.append("⚠ Contains sequential letters")
        
        # Determine strength
        score = max(0, min(100, score))
        
        if score >= 80:
            strength = "Strong"
            color = "green"
        elif score >= 60:
            strength = "Good"
            color = "blue"
        elif score >= 40:
            strength = "Fair"
            color = "orange"
        else:
            strength = "Weak"
            color = "red"
        
        self.strength_label.setText(f"Strength: {strength}")
        self.strength_label.setStyleSheet(f"color: {color};")
        self.strength_bar.setValue(score)
        self.strength_bar.setStyleSheet(f"QProgressBar::chunk {{ background-color: {color}; }}")
        
        self.results_text.setPlainText("\n".join(feedback))
    
    def generate_password(self):
        length = 16
        chars = string.ascii_letters + string.digits + string.punctuation
        password = ''.join(secrets.choice(chars) for _ in range(length))
        self.generated_password.setText(password)
