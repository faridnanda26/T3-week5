"""
Nama    : Farid Nanda Syauqi
NIM     : F1D02310050
Kelas   : C
"""

import sys
import os
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QTextEdit,
    QStyle, QFileDialog, QLabel, QMessageBox,
    QFontDialog
)
from PySide6.QtGui import QAction, QKeySequence, QIcon
from PySide6.QtCore import Qt

class Notepad(QMainWindow):
    def __init__(self):
        super().__init__()
        self.resize(700,500)
        self.center_on_screen()

        self.current_file = None
        self.is_modified = False

        self.setup_ui()
        self.create_actions()
        self.create_menus()
        self.create_toolbars()

        self.status_wrap = QLabel("UTF-8 | Word Wrap: OFF")
        self.statusBar().showMessage("Ready")
        self.statusBar().addPermanentWidget(self.status_wrap)

    def setup_ui(self):
        self.central = QTextEdit()
        self.central.setObjectName("central")
        self.central.setPlaceholderText("Ketik Sesuatu Disini...")
        self.central.textChanged.connect(self.on_text_changed)
        self.central.cursorPositionChanged.connect(self.update_status)
        self.setCentralWidget(self.central)

    def create_actions(self):
        style = self.style()

        # New
        self.new_action = QAction("&New", self)
        self.new_action.setIcon(style.standardIcon(QStyle.SP_FileIcon))
        self.new_action.setShortcut(QKeySequence.New)
        self.new_action.setStatusTip("Create new document")
        self.new_action.triggered.connect(self.new_file)

        # Open
        self.open_action = QAction("&Open", self)
        self.open_action.setIcon(style.standardIcon(QStyle.SP_DialogOpenButton))
        self.open_action.setShortcut(QKeySequence.Open)
        self.open_action.setStatusTip("Open document")
        self.open_action.triggered.connect(self.open_file)

        # Save
        self.save_action = QAction("&Save", self)
        self.save_action.setIcon(style.standardIcon(QStyle.SP_DialogSaveButton))
        self.save_action.setShortcut(QKeySequence.Save)
        self.save_action.setStatusTip("Save document")
        self.save_action.triggered.connect(self.save_file)

        # Save As
        self.saveAs_action = QAction("Save As", self)
        self.saveAs_action.setShortcut(QKeySequence.SaveAs)
        self.saveAs_action.setStatusTip("Save As document")
        self.saveAs_action.triggered.connect(self.save_file_as)

        # Exit
        self.exit_action = QAction("E&xit", self)
        self.exit_action.setShortcut("Ctrl+Q")
        self.exit_action.setStatusTip("Exit application")
        self.exit_action.triggered.connect(self.close)

        # Undo
        self.undo_action = QAction("Undo", self)
        self.undo_action.setShortcut(QKeySequence.Undo)
        self.undo_action.setStatusTip("Undo document")
        self.undo_action.triggered.connect(self.central.undo)

        # Redo
        self.redo_action = QAction("Redo", self)
        self.redo_action.setShortcut(QKeySequence.Redo)
        self.redo_action.setStatusTip("Redo document")
        self.redo_action.triggered.connect(self.central.redo)

        # Cut
        self.cut_action = QAction("Cut", self)
        self.cut_action.setShortcut(QKeySequence.Cut)
        self.cut_action.setStatusTip("Cut document")
        self.cut_action.triggered.connect(self.central.cut)

        # Copy
        self.copy_action = QAction("&Copy", self)
        self.copy_action.setShortcut(QKeySequence.Copy)
        self.copy_action.setStatusTip("Copy document")
        self.copy_action.triggered.connect(self.central.copy)

        # Paste
        self.paste_action = QAction("Paste", self)
        self.paste_action.setShortcut(QKeySequence.Paste)
        self.paste_action.setStatusTip("Paste document")
        self.paste_action.triggered.connect(self.central.paste)

        # Select All
        self.selectAll_action = QAction("Select &All", self)
        self.selectAll_action.setShortcut(QKeySequence.SelectAll)
        self.selectAll_action.setStatusTip("Select All document")
        self.selectAll_action.triggered.connect(self.central.selectAll)

        # Font
        self.font_action = QAction("Font", self)
        self.font_action.setStatusTip("Font document")
        self.font_action.triggered.connect(self.font_file)

        # Word Wrap
        self.wordWrap_action = QAction("Word Wrap", self)
        self.wordWrap_action.setStatusTip("Word Wrap document")
        self.wordWrap_action.setCheckable(True)
        self.wordWrap_action.setChecked(False)
        self.wordWrap_action.triggered.connect(self.toggle_wrap)

        # About
        self.about_action = QAction("About", self)
        self.about_action.setIcon(style.standardIcon(QStyle.SP_MessageBoxInformation))
        self.about_action.setStatusTip("About")

        # Find
        self.find_action = QAction("&Find", self)
        self.find_action.setShortcut(QKeySequence.Find)
        self.find_action.setStatusTip("Find")

    def create_menus(self):
        menu_bar = self.menuBar()

        file_menu = menu_bar.addMenu("&File")
        file_menu.addAction(self.new_action)
        file_menu.addAction(self.open_action)
        file_menu.addAction(self.save_action)
        file_menu.addAction(self.saveAs_action)
        file_menu.addSeparator()
        file_menu.addAction(self.exit_action)

        edit_menu = menu_bar.addMenu("&Edit")
        edit_menu.addAction(self.undo_action)
        edit_menu.addAction(self.redo_action)
        edit_menu.addAction(self.cut_action)
        edit_menu.addAction(self.copy_action)
        edit_menu.addAction(self.paste_action)
        edit_menu.addAction(self.selectAll_action)

        format_menu = menu_bar.addMenu("Format")
        format_menu.addAction(self.font_action)
        format_menu.addAction(self.wordWrap_action)

        help_menu = menu_bar.addMenu("Help")
        help_menu.addAction(self.about_action)

    def create_toolbars(self):
        file_toolbar = self.addToolBar("File")
        file_toolbar.setToolButtonStyle(Qt.ToolButtonTextBesideIcon)
        file_toolbar.addAction(self.new_action)
        file_toolbar.addAction(self.open_action)
        file_toolbar.addAction(self.save_action)

        edit_toolbar = self.addToolBar("Edit")
        edit_toolbar.setToolButtonStyle(Qt.ToolButtonTextBesideIcon)
        edit_toolbar.addAction(self.cut_action)
        edit_toolbar.addAction(self.copy_action)
        edit_toolbar.addAction(self.paste_action)

        find_toolbar = self.addToolBar("Find")
        find_toolbar.setToolButtonStyle(Qt.ToolButtonTextBesideIcon)
        find_toolbar.addAction(self.find_action)

    def new_file(self):
        """Membuat file baru"""
        # Cek dulu apakah ada perubahan yang belum disimpan
        if self.maybe_save():
            self.central.clear()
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
            
            self.central.setPlainText(content)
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
            content = self.central.toPlainText()
            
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

    def font_file(self):
        font, ok = QFontDialog.getFont(
            self.central.font(),
            self,
            "Pilih Font"
        )

    def toggle_wrap(self, checked):
        if checked:
            self.central.setLineWrapMode(QTextEdit.WidgetWidth)
            self.status_wrap.setText("UTF-8 | Word Wrap: ON")
        else:
            self.central.setLineWrapMode(QTextEdit.NoWrap)
            self.status_wrap.setText("UTF-8 | Word Wrap: OFF")

    def update_status(self):
        text = self.central.toPlainText()

        # jumlah karakter
        char_count = len(text)

        # jumlah baris
        line_count = self.central.document().blockCount()

        # posisi cursor
        cursor = self.central.textCursor()
        current_line = cursor.blockNumber() + 1
        current_col = cursor.columnNumber() + 1

        # tampilkan di status bar
        self.statusBar().showMessage(
            f"Ln {current_line}, Col {current_col} | {line_count} lines | {char_count} chars"
        )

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
        self.update_status()
    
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

    def center_on_screen(self):
        screen = QApplication.primaryScreen().geometry()
        x = (screen.width() - self.width()) // 2
        y = (screen.height() - self.height()) // 2
        self.move(x, y)

def load_stylesheet(filepath):
        """Load QSS dari file dan return sebagai string"""
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                return f.read()
        except FileNotFoundError:
            print(f"File QSS tidak ditemukan: {filepath}")
            return ""

if __name__ == "__main__":
    app = QApplication(sys.argv)
    stylesheet = load_stylesheet("style.qss")
    app.setStyleSheet(stylesheet)

    window = Notepad()
    window.show()
    sys.exit(app.exec())