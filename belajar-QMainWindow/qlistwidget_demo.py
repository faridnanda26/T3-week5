import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout,
    QHBoxLayout, QListWidget, QListWidgetItem, QPushButton,
    QLineEdit, QLabel, QMessageBox
)
from PySide6.QtCore import Qt

class ListDemo(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("QListWidget Demo")
        self.setGeometry(100, 100, 400, 500)
        self.setup_ui()

    def setup_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)

        # Input area
        input_layout = QHBoxLayout()
        self.input_field = QLineEdit()
        self.input_field.setPlaceholderText("Ketik item baru...")
        add_btn = QPushButton("Tambah")
        add_btn.clicked.connect(self.add_item)
        input_layout.addWidget(self.input_field)
        input_layout.addWidget(add_btn)
        layout.addLayout(input_layout)

        # List widget
        self.list_widget = QListWidget()
        self.list_widget.addItems(["Python", "Java", "C++", "JavaScript"])
        self.list_widget.itemClicked.connect(self.on_item_clicked)
        layout.addWidget(self.list_widget)

        # Buttons
        btn_layout = QHBoxLayout()
        del_btn = QPushButton("Hapus Terpilih")
        del_btn.clicked.connect(self.delete_item)
        clear_btn = QPushButton("Hapus Semua")
        clear_btn.clicked.connect(self.list_widget.clear)
        btn_layout.addWidget(del_btn)
        btn_layout.addWidget(clear_btn)
        layout.addLayout(btn_layout)

        self.status_label = QLabel("Pilih item dari list")
        layout.addWidget(self.status_label)

    def add_item(self):
        text = self.input_field.text().strip()
        if text:
            self.list_widget.addItem(text)
            self.input_field.clear()

    def delete_item(self):
        current = self.list_widget.currentRow()
        if current >= 0:
            self.list_widget.takeItem(current)

    def on_item_clicked(self, item):
        self.status_label.setText(f"Dipilih: {item.text()}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ListDemo()
    window.show()
    sys.exit(app.exec())