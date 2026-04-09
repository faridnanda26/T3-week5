import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QTextEdit

def load_stylesheet(filepath):
    """Load QSS dari file dan return sebagai string"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        print(f"File QSS tidak ditemukan: {filepath}")
        return ""

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("App dengan QSS File")
        self.setGeometry(100, 100, 600, 400)
        self.setCentralWidget(QTextEdit())
        self.statusBar().showMessage("Ready")

if __name__ == "__main__":
    app = QApplication(sys.argv)

    # Load QSS dari file dan terapkan ke seluruh aplikasi
    stylesheet = load_stylesheet("style.qss")
    app.setStyleSheet(stylesheet)

    window = MainWindow()
    window.show()
    sys.exit(app.exec())