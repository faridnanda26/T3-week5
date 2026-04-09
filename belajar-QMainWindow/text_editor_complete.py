import sys
import os
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QTextEdit, 
    QFileDialog, QMessageBox, QStyle
)
from PySide6.QtGui import QAction, QKeySequence

class TextEditor(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Text Editor")
        self.setGeometry(100, 100, 800, 600)
        
        # ===== STATE TRACKING =====
        self.current_file = None    # Path file saat ini
        self.is_modified = False   # Flag perubahan
        
        # Setup UI
        self.text_edit = QTextEdit()
        self.setCentralWidget(self.text_edit)
        
        # Connect signal untuk tracking perubahan
        self.text_edit.textChanged.connect(self.on_text_changed)
        
        self.create_actions()
        self.create_menus()
        self.create_toolbars()
        
        self.statusBar().showMessage("Ready")
        self.update_title()
    
    def create_actions(self):
        """Membuat semua actions dengan icon dan shortcut"""
        style = self.style()
        
        # New Action
        self.new_action = QAction("&New", self)
        self.new_action.setIcon(style.standardIcon(QStyle.SP_FileIcon))
        self.new_action.setShortcut(QKeySequence.New)
        self.new_action.setStatusTip("Create new file")
        self.new_action.triggered.connect(self.new_file)
        
        # Open Action
        self.open_action = QAction("&Open...", self)
        self.open_action.setIcon(style.standardIcon(QStyle.SP_DialogOpenButton))
        self.open_action.setShortcut(QKeySequence.Open)
        self.open_action.setStatusTip("Open existing file")
        self.open_action.triggered.connect(self.open_file)
        
        # Save Action
        self.save_action = QAction("&Save", self)
        self.save_action.setIcon(style.standardIcon(QStyle.SP_DialogSaveButton))
        self.save_action.setShortcut(QKeySequence.Save)
        self.save_action.setStatusTip("Save file")
        self.save_action.triggered.connect(self.save_file)
        
        # Save As Action
        self.saveas_action = QAction("Save &As...", self)
        self.saveas_action.setShortcut(QKeySequence.SaveAs)
        self.saveas_action.setStatusTip("Save file with new name")
        self.saveas_action.triggered.connect(self.save_file_as)
        
        # Exit Action
        self.exit_action = QAction("E&xit", self)
        self.exit_action.setShortcut("Ctrl+Q")
        self.exit_action.setStatusTip("Exit application")
        self.exit_action.triggered.connect(self.close)
    
    def create_menus(self):
        """Membuat menu bar"""
        file_menu = self.menuBar().addMenu("&File")
        file_menu.addAction(self.new_action)
        file_menu.addAction(self.open_action)
        file_menu.addSeparator()
        file_menu.addAction(self.save_action)
        file_menu.addAction(self.saveas_action)
        file_menu.addSeparator()
        file_menu.addAction(self.exit_action)
    
    def create_toolbars(self):
        """Membuat toolbar"""
        toolbar = self.addToolBar("File")
        toolbar.addAction(self.new_action)
        toolbar.addAction(self.open_action)
        toolbar.addAction(self.save_action)
    
    # ===== FILE OPERATIONS =====
    
    def new_file(self):
        """Membuat file baru"""
        # Cek dulu apakah ada perubahan yang belum disimpan
        if self.maybe_save():
            self.text_edit.clear()
            self.current_file = None
            self.is_modified = False
            self.update_title()
            self.statusBar().showMessage("New file created", 3000)
    
    def open_file(self):
        """Membuka file yang sudah ada"""
        # Cek dulu apakah ada perubahan yang belum disimpan
        if self.maybe_save():
            file_path, _ = QFileDialog.getOpenFileName(
                self,
                "Open File",
                "",
                "Text Files (*.txt);;Python Files (*.py);;All Files (*)"
            )
            
            if file_path:
                self.load_file(file_path)
    
    def load_file(self, file_path):
        """Load file ke text editor"""
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                content = file.read()
            
            self.text_edit.setPlainText(content)
            self.current_file = file_path
            self.is_modified = False
            self.update_title()
            self.statusBar().showMessage(f"Loaded: {file_path}", 3000)
        
        except Exception as e:
            QMessageBox.critical(
                self,
                "Error",
                f"Cannot open file:\n{str(e)}"
            )
    
    def save_file(self):
        """Menyimpan file"""
        if self.current_file:
            # Jika sudah ada file, simpan langsung
            self.write_file(self.current_file)
        else:
            # Jika belum ada file, tampilkan Save As
            self.save_file_as()
    
    def save_file_as(self):
        """Menyimpan file dengan nama baru"""
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Save File",
            self.current_file or "untitled.txt",
            "Text Files (*.txt);;Python Files (*.py);;All Files (*)"
        )
        
        if file_path:
            self.write_file(file_path)
    
    def write_file(self, file_path):
        """Menulis konten ke file"""
        try:
            content = self.text_edit.toPlainText()
            
            with open(file_path, 'w', encoding='utf-8') as file:
                file.write(content)
            
            self.current_file = file_path
            self.is_modified = False
            self.update_title()
            self.statusBar().showMessage(f"Saved: {file_path}", 3000)
        
        except Exception as e:
            QMessageBox.critical(
                self,
                "Error",
                f"Cannot save file:\n{str(e)}"
            )
    
    # ===== HELPER METHODS =====
    
    def maybe_save(self):
        """
        Cek apakah perlu menyimpan perubahan.
        Return True jika boleh melanjutkan (sudah disimpan/discard).
        Return False jika user memilih Cancel.
        """
        if not self.is_modified:
            return True
        
        reply = QMessageBox.question(
            self,
            "Unsaved Changes",
            "Document has been modified.\nDo you want to save changes?",
            QMessageBox.Save | QMessageBox.Discard | QMessageBox.Cancel,
            QMessageBox.Save
        )
        
        if reply == QMessageBox.Save:
            self.save_file()
            # Return True hanya jika berhasil disimpan
            return not self.is_modified
        elif reply == QMessageBox.Discard:
            return True
        else:  # Cancel
            return False
    
    def on_text_changed(self):
        """Handler saat text berubah"""
        self.is_modified = True
        self.update_title()
    
    def update_title(self):
        """Update window title dengan nama file dan status modified"""
        if self.current_file:
            filename = os.path.basename(self.current_file)
        else:
            filename = "Untitled"
        
        # Tambahkan asterisk (*) jika ada perubahan
        modified_marker = " *" if self.is_modified else ""
        self.setWindowTitle(f"{filename}{modified_marker} - Text Editor")
    
    def closeEvent(self, event):
        """Override closeEvent untuk konfirmasi sebelum tutup"""
        if self.maybe_save():
            event.accept()
        else:
            event.ignore()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    editor = TextEditor()
    editor.show()
    sys.exit(app.exec())