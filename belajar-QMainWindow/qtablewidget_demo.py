import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout,
    QTableWidget, QTableWidgetItem, QPushButton, QHBoxLayout
)
from PySide6.QtCore import Qt

class TableDemo(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("QTableWidget Demo")
        self.setGeometry(100, 100, 600, 400)
        self.setup_ui()

    def setup_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)

        # Buat tabel: 4 baris, 3 kolom
        self.table = QTableWidget(4, 3)
        self.table.setHorizontalHeaderLabels(["Nama", "Jurusan", "Nilai"])

        # Isi data
        data = [
            ("Andi", "Informatika", "85"),
            ("Budi", "Sistem Informasi", "90"),
            ("Citra", "Informatika", "78"),
            ("Dina", "Teknik Komputer", "92"),
        ]
        for row, (nama, jurusan, nilai) in enumerate(data):
            self.table.setItem(row, 0, QTableWidgetItem(nama))
            self.table.setItem(row, 1, QTableWidgetItem(jurusan))
            item = QTableWidgetItem(nilai)
            item.setTextAlignment(Qt.AlignCenter)
            self.table.setItem(row, 2, item)

        # Stretch kolom terakhir
        self.table.horizontalHeader().setStretchLastSection(True)
        layout.addWidget(self.table)

        # Tombol sorting
        sort_btn = QPushButton("Sort by Nama")
        sort_btn.clicked.connect(lambda: self.table.sortItems(0))
        layout.addWidget(sort_btn)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = TableDemo()
    window.show()
    sys.exit(app.exec())