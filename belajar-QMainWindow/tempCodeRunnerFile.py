self.new_action = QAction("&New", self)
        self.new_action.setShortcut(QKeySequence.New)
        self.new_action.setStatusTip("Buat dokumen baru")
        self.new_action.triggered.connect(self.new_document)