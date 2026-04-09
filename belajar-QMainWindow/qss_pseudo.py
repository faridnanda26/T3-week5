import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton,
    QCheckBox, QLineEdit, QListWidget
)

class PseudoDemo(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Pseudo-states Demo")
        self.setGeometry(100, 100, 400, 400)
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout(self)

        btn = QPushButton("Hover & Press Me")
        checkbox = QCheckBox("Centang saya")
        line_edit = QLineEdit()
        line_edit.setPlaceholderText("Klik untuk fokus...")
        list_widget = QListWidget()
        list_widget.addItems(["Item 1", "Item 2", "Item 3"])

        layout.addWidget(btn)
        layout.addWidget(checkbox)
        layout.addWidget(line_edit)
        layout.addWidget(list_widget)

        self.setStyleSheet("""
            QWidget { background: #fff; font-size: 14px; padding: 5px; }

            /* Button pseudo-states */
            QPushButton {
                background: #3498db;
                color: white;
                border: none;
                border-radius: 6px;
                padding: 10px;
            }
            QPushButton:hover {
                background: #2980b9;
                border: 2px solid #1a6fa8;
            }
            QPushButton:pressed {
                background: #1f6fa8;
                padding-top: 12px;  /* efek "tertekan" */
            }

            /* Checkbox pseudo-states */
            QCheckBox { spacing: 8px; }
            QCheckBox::indicator {
                width: 18px; height: 18px;
                border: 2px solid #bdc3c7;
                border-radius: 3px;
            }
            QCheckBox::indicator:checked {
                background: #27ae60;
                border-color: #27ae60;
            }
            QCheckBox::indicator:hover {
                border-color: #3498db;
            }

            /* LineEdit focus */
            QLineEdit {
                border: 2px solid #bdc3c7;
                border-radius: 6px;
                padding: 8px;
            }
            QLineEdit:focus {
                border-color: #3498db;
                background: #eaf4fd;
            }

            /* List selection */
            QListWidget::item { padding: 8px; }
            QListWidget::item:selected {
                background: #3498db;
                color: white;
                border-radius: 4px;
            }
            QListWidget::item:hover {
                background: #d6eaf8;
            }
        """)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = PseudoDemo()
    window.show()
    sys.exit(app.exec())