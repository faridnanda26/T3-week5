import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout,
    QPushButton, QLabel, QTextEdit, QHBoxLayout
)
from PySide6.QtGui import QAction

# ===== DEFINISI TEMA =====

LIGHT_THEME = """
    QMainWindow, QWidget {
        background-color: #f5f6fa;
        color: #2c3e50;
    }
    QTextEdit {
        background: white;
        color: #2c3e50;
        border: 1px solid #ddd;
        border-radius: 6px;
        padding: 8px;
    }
    QPushButton {
        background-color: #3498db;
        color: white;
        border: none;
        border-radius: 6px;
        padding: 8px 16px;
        font-weight: bold;
    }
    QPushButton:hover { background-color: #2980b9; }
    QLabel { color: #2c3e50; font-size: 14px; }
    QMenuBar { background: #2c3e50; color: white; }
    QMenuBar::item:selected { background: #3498db; }
    QStatusBar { background: #ecf0f1; color: #7f8c8d; }
"""

DARK_THEME = """
    QMainWindow, QWidget {
        background-color: #1a1a2e;
        color: #e0e0e0;
    }
    QTextEdit {
        background: #16213e;
        color: #e0e0e0;
        border: 1px solid #0f3460;
        border-radius: 6px;
        padding: 8px;
    }
    QPushButton {
        background-color: #0f3460;
        color: #e0e0e0;
        border: 1px solid #e94560;
        border-radius: 6px;
        padding: 8px 16px;
        font-weight: bold;
    }
    QPushButton:hover { background-color: #e94560; color: white; }
    QLabel { color: #e0e0e0; font-size: 14px; }
    QMenuBar { background: #16213e; color: #e0e0e0; }
    QMenuBar::item:selected { background: #0f3460; }
    QStatusBar { background: #16213e; color: #7f8c8d; }
"""


class ThemeApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Light/Dark Theme Demo")
        self.setGeometry(100, 100, 600, 450)
        self.is_dark = False  # State tema saat ini

        self.setup_ui()
        self.setup_menu()
        self.apply_theme()  # Terapkan tema awal

    def setup_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)

        self.theme_label = QLabel("Tema Aktif: Light Mode ☀️")
        self.theme_label.setStyleSheet("font-size: 16px; font-weight: bold; padding: 10px;")

        self.text_edit = QTextEdit()
        self.text_edit.setPlaceholderText("Ketik sesuatu di sini...")

        btn_layout = QHBoxLayout()
        self.toggle_btn = QPushButton("🌙 Switch to Dark Mode")
        self.toggle_btn.clicked.connect(self.toggle_theme)
        btn_layout.addWidget(self.toggle_btn)

        layout.addWidget(self.theme_label)
        layout.addWidget(self.text_edit)
        layout.addLayout(btn_layout)

        self.statusBar().showMessage("Light Mode aktif")

    def setup_menu(self):
        view_menu = self.menuBar().addMenu("&View")
        toggle_action = QAction("Toggle Dark Mode", self)
        toggle_action.setShortcut("Ctrl+Shift+T")
        toggle_action.triggered.connect(self.toggle_theme)
        view_menu.addAction(toggle_action)

    def toggle_theme(self):
        """Toggle antara light dan dark theme"""
        self.is_dark = not self.is_dark
        self.apply_theme()

    def apply_theme(self):
        """Terapkan tema sesuai state is_dark"""
        if self.is_dark:
            QApplication.instance().setStyleSheet(DARK_THEME)
            self.theme_label.setText("Tema Aktif: Dark Mode 🌙")
            self.toggle_btn.setText("☀️ Switch to Light Mode")
            self.statusBar().showMessage("Dark Mode aktif")
        else:
            QApplication.instance().setStyleSheet(LIGHT_THEME)
            self.theme_label.setText("Tema Aktif: Light Mode ☀️")
            self.toggle_btn.setText("🌙 Switch to Dark Mode")
            self.statusBar().showMessage("Light Mode aktif")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ThemeApp()
    window.show()
    sys.exit(app.exec())