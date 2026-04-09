import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QTextEdit, QFileDialog, QLabel, QMessageBox
)

class SimpleEditor(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Editor Sederhana")
        self.setGeometry(100, 100, 600, 450)
        
        # Variabel untuk menyimpan path file saat ini
        self.current_file = None
        
        self.setup_ui()
    
    def setup_ui(self):
        layout = QVBoxLayout(self)
        
        # Label untuk menampilkan nama file
        self.file_label = QLabel("File: Belum ada file yang dibuka")
        layout.addWidget(self.file_label)
        
        # Tombol-tombol dalam layout horizontal
        btn_layout = QHBoxLayout()
        
        self.new_btn = QPushButton("New")
        self.new_btn.clicked.connect(self.new_file)
        btn_layout.addWidget(self.new_btn)
        
        self.open_btn = QPushButton("Open")
        self.open_btn.clicked.connect(self.open_file)
        btn_layout.addWidget(self.open_btn)
        
        self.save_btn = QPushButton("Save")
        self.save_btn.clicked.connect(self.save_file)
        btn_layout.addWidget(self.save_btn)
        
        self.saveas_btn = QPushButton("Save As")
        self.saveas_btn.clicked.connect(self.save_file_as)
        btn_layout.addWidget(self.saveas_btn)
        
        layout.addLayout(btn_layout)
        
        # Text area
        self.text_area = QTextEdit()
        self.text_area.setPlaceholderText("Ketik teks di sini...")
        layout.addWidget(self.text_area)
    
    def new_file(self):
        """Membuat dokumen baru (kosongkan text area)"""
        self.text_area.clear()
        self.current_file = None
        self.file_label.setText("File: Dokumen Baru")
    
    def open_file(self):
        """Membuka file yang sudah ada"""
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Buka File",
            "",
            "Text Files (*.txt);;All Files (*)"
        )
        
        if file_path:
            try:
                with open(file_path, 'r', encoding='utf-8') as file:
                    content = file.read()
                
                self.text_area.setText(content)
                self.current_file = file_path
                self.file_label.setText(f"File: {file_path}")
            
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Gagal membuka file:\n{e}")
    
    def save_file(self):
        """Menyimpan file (ke file yang sama jika sudah ada)"""
        if self.current_file:
            # Jika sudah ada file yang dibuka, simpan langsung
            self.write_to_file(self.current_file)
        else:
            # Jika belum ada file, tampilkan Save As
            self.save_file_as()
    
    def save_file_as(self):
        """Menyimpan file dengan nama baru"""
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Simpan File Sebagai",
            self.current_file or "dokumen.txt",
            "Text Files (*.txt);;All Files (*)"
        )
        
        if file_path:
            self.write_to_file(file_path)
    
    def write_to_file(self, file_path):
        """Method helper untuk menulis ke file"""
        try:
            content = self.text_area.toPlainText()
            
            with open(file_path, 'w', encoding='utf-8') as file:
                file.write(content)
            
            self.current_file = file_path
            self.file_label.setText(f"File: {file_path}")
            QMessageBox.information(self, "Sukses", "File berhasil disimpan!")
        
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal menyimpan file:\n{e}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = SimpleEditor()
    window.show()
    sys.exit(app.exec())