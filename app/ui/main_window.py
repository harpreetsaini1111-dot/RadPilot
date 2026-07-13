from PySide6.QtWidgets import (
    QHBoxLayout,
    QListWidget,
    QMainWindow,
    QStatusBar,
    QTextEdit,
    QToolBar,
    QWidget,
)


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("RadPilot v0.1")
        self.resize(1400, 900)

        self.build_ui()

    def build_ui(self):

        # ---------- Toolbar ----------
        toolbar = QToolBar("Main Toolbar")
        self.addToolBar(toolbar)

        # ---------- Status Bar ----------
        status = QStatusBar()
        status.showMessage("Ready")
        self.setStatusBar(status)

        # ---------- Central Widget ----------
        central = QWidget()
        self.setCentralWidget(central)

        layout = QHBoxLayout(central)

        # ---------- Sidebar ----------
        sidebar = QListWidget()
        sidebar.setMaximumWidth(220)

        sidebar.addItems(
            [
                "🏠 Home",
                "👤 Patient",
                "📝 Reports",
                "🩻 Viewer",
                "🤖 AI Assistant",
                "🎤 Speech",
                "📂 Templates",
                "⚙ Settings",
                "ℹ About",
            ]
        )

        # ---------- Workspace ----------
        workspace = QTextEdit()
        workspace.setReadOnly(True)
        workspace.setText("Welcome to RadPilot\n\n" "Select a module from the sidebar.")

        layout.addWidget(sidebar)
        layout.addWidget(workspace)

        self.sidebar = sidebar
        self.workspace = workspace

        self.sidebar.currentTextChanged.connect(self.change_page)
        self.sidebar.setCurrentRow(0)

    def change_page(self, page):

        pages = {
            "🏠 Home": "Welcome to RadPilot\n\nReady to work.",
            "👤 Patient": "Patient Module\n\nSearch, create and manage patients.",
            "📝 Reports": "Report Module\n\nCreate and edit radiology reports.",
            "🩻 Viewer": "Viewer Module\n\nDICOM Viewer Integration.",
            "🤖 AI Assistant": "AI Assistant\n\nGenerate and improve reports.",
            "🎤 Speech": "Speech Recognition\n\nDictate your findings.",
            "📂 Templates": "Templates\n\nManage report templates.",
            "⚙ Settings": "Application Settings.",
            "ℹ About": "RadPilot\nVersion 0.1",
        }

        self.workspace.setText(pages.get(page, "Module Not Available"))

        self.statusBar().showMessage(page)
