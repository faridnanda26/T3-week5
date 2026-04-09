import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout,
    QPushButton, QTextEdit, QFileDialog, QLabel
)

class OpenFileDemo(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Contoh Open File Sederhana")
        self.setGeometry(100, 100, 500, 400)
        self.setup_ui()
    
    def setup_ui(self):
        layout = QVBoxLayout(self)
        
        # Label info
        self.info_label = QLabel("Klik tombol untuk membuka file teks")
        layout.addWidget(self.info_label)
        
        # Tombol Open
        self.open_btn = QPushButton("Open File")
        self.open_btn.clicked.connect(self.open_file)
        layout.addWidget(self.open_btn)
        
        # Text area untuk menampilkan isi file
        self.text_area = QTextEdit()
        self.text_area.setPlaceholderText("Isi file akan tampil di sini...")
        layout.addWidget(self.text_area)
    
    def open_file(self):
        """Membuka file dan menampilkan isinya"""
        
        # LANGKAH 1: Tampilkan dialog untuk memilih file
        file_path, _ = QFileDialog.getOpenFileName(
            self,                          # Parent widget
            "Pilih File",                  # Judul dialog
            "",                             # Direktori awal (kosong = default)
            "Text Files (*.txt);;All Files (*)"  # Filter file
        )
        
        # LANGKAH 2: Cek apakah user memilih file (tidak cancel)
        if file_path:
            # LANGKAH 3: Buka dan baca file
            with open(file_path, 'r', encoding='utf-8') as file:
                content = file.read()
            
            # LANGKAH 4: Tampilkan isi file ke text area
            self.text_area.setText(content)
            
            # Update label info
            self.info_label.setText(f"File: {file_path}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = OpenFileDemo()
    window.show()
    sys.exit(app.exec())