import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel
)

class SelectorDemo(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("QSS Selector Demo")
        self.setGeometry(100, 100, 350, 300)
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout(self)

        # Tombol dengan objectName berbeda
        btn_primary = QPushButton("Primary")
        btn_primary.setObjectName("primaryBtn")

        btn_success = QPushButton("Success")
        btn_success.setObjectName("successBtn")

        btn_danger = QPushButton("Danger")
        btn_danger.setObjectName("dangerBtn")

        btn_disabled = QPushButton("Disabled")
        btn_disabled.setEnabled(False)

        layout.addWidget(QLabel("Contoh Selector berdasarkan objectName:"))
        layout.addWidget(btn_primary)
        layout.addWidget(btn_success)
        layout.addWidget(btn_danger)
        layout.addWidget(btn_disabled)

        # Terapkan QSS dengan selector objectName (#)
        self.setStyleSheet("""
            QWidget {
                background: #f0f0f0;
                font-size: 14px;
                color: black;
            }

            QPushButton {
                padding: 10px 20px;
                border-radius: 6px;
                border: none;
                font-weight: bold;
                color: white;
            }

            QPushButton#primaryBtn {
                background-color: #3498db;
            }
            QPushButton#primaryBtn:hover {
                background-color: #2980b9;
            }

            QPushButton#successBtn {
                background-color: #27ae60;
            }
            QPushButton#successBtn:hover {
                background-color: #219a52;
            }

            QPushButton#dangerBtn {
                background-color: #e74c3c;
            }
            QPushButton#dangerBtn:hover {
                background-color: #c0392b;
            }

            QPushButton:disabled {
                background-color: #bdc3c7;
                color: #7f8c8d;
            }
        """)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = SelectorDemo()
    window.show()
    sys.exit(app.exec())