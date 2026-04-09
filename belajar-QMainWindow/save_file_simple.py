import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout,
    QPushButton, QTextEdit, QFileDialog, QLabel, QMessageBox
)

class SaveFileDemo(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Contoh Save File Sederhana")
        self.setGeometry(100, 100, 500, 400)
        self.setup_ui()
    
    def setup_ui(self):
        layout = QVBoxLayout(self)
        
        # Label info
        self.info_label = QLabel("Ketik sesuatu, lalu klik Save untuk menyimpan")
        layout.addWidget(self.info_label)
        
        # Text area untuk menulis
        self.text_area = QTextEdit()
        self.text_area.setPlaceholderText("Ketik teks di sini...")
        layout.addWidget(self.text_area)
        
        # Tombol Save
        self.save_btn = QPushButton("Save File")
        self.save_btn.clicked.connect(self.save_file)
        layout.addWidget(self.save_btn)
    
    def save_file(self):
        """Menyimpan isi text area ke file"""
        
        # LANGKAH 1: Tampilkan dialog untuk memilih lokasi save
        file_path, _ = QFileDialog.getSaveFileName(
            self,                          # Parent widget
            "Simpan File",                 # Judul dialog
            "dokumen.txt",                 # Nama file default
            "Text Files (*.txt);;All Files (*)"  # Filter file
        )
        
        # LANGKAH 2: Cek apakah user memilih lokasi (tidak cancel)
        if file_path:
            # LANGKAH 3: Ambil konten dari text area
            content = self.text_area.toPlainText()
            
            # LANGKAH 4: Tulis konten ke file
            with open(file_path, 'w', encoding='utf-8') as file:
                file.write(content)
            
            # LANGKAH 5: Tampilkan pesan sukses
            self.info_label.setText(f"File disimpan: {file_path}")
            QMessageBox.information(self, "Sukses", "File berhasil disimpan!")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = SaveFileDemo()
    window.show()
    sys.exit(app.exec())