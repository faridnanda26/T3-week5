import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout,
    QPushButton, QLabel, QLineEdit
)

class QSSBasicDemo(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("QSS Basic Demo")
        self.setGeometry(100, 100, 400, 300)
        self.setup_ui()
        self.apply_styles()

    def setup_ui(self):
        layout = QVBoxLayout(self)

        self.title_label = QLabel("Judul Aplikasi")
        self.input_field = QLineEdit()
        self.input_field.setPlaceholderText("Masukkan teks...")
        self.primary_btn = QPushButton("Tombol Primary")
        self.danger_btn = QPushButton("Tombol Danger")

        layout.addWidget(self.title_label)
        layout.addWidget(self.input_field)
        layout.addWidget(self.primary_btn)
        layout.addWidget(self.danger_btn)

    def apply_styles(self):
        # Style untuk window utama
        self.setStyleSheet("""
            QWidget {
                background-color: #f5f6fa;
                font-family: Segoe UI, Arial;
                font-size: 14px;
            }
        """)

        # Style per widget
        self.title_label.setStyleSheet("""
            QLabel {
                font-size: 20px;
                font-weight: bold;
                color: #2c3e50;
                padding: 10px;
            }
        """)

        self.input_field.setStyleSheet("""
            QLineEdit {
                border: 2px solid #bdc3c7;
                border-radius: 6px;
                padding: 8px 12px;
                font-size: 14px;
                background: white;
            }
            QLineEdit:focus {
                border-color: #3498db;
            }
        """)

        self.primary_btn.setStyleSheet("""
            QPushButton {
                background-color: #3498db;
                color: white;
                border: none;
                border-radius: 6px;
                padding: 10px 20px;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #2980b9;
            }
            QPushButton:pressed {
                background-color: #1f6fa8;
            }
        """)

        self.danger_btn.setStyleSheet("""
            QPushButton {
                background-color: #e74c3c;
                color: white;
                border: none;
                border-radius: 6px;
                padding: 10px 20px;
                font-size: 14px;
            }
            QPushButton:hover { background-color: #c0392b; }
            QPushButton:pressed { background-color: #a93226; }
        """)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = QSSBasicDemo()
    window.show()
    sys.exit(app.exec())