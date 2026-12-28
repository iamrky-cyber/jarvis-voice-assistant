from PyQt5 import QtCore, QtWidgets

STYLE = """
QFrame#card { background: #12161c; border: 1px solid #2a323e; border-radius: 14px; }
QLabel { color: #8b95a5; font: 10pt "Segoe UI"; border: none; }
QLabel#title { color: #e6e9ee; font: 600 30pt "Segoe UI"; }
QProgressBar { background: #2a323e; border: none; border-radius: 2px; }
QProgressBar::chunk { background: #5b9dff; border-radius: 2px; }
"""


class Ui_SplashScreen(object):
    def setupUi(self, window):
        window.resize(560, 300)
        window.setWindowFlag(QtCore.Qt.FramelessWindowHint)
        window.setAttribute(QtCore.Qt.WA_TranslucentBackground)
        window.setStyleSheet(STYLE)
        central = QtWidgets.QWidget(window)
        window.setCentralWidget(central)
        outer = QtWidgets.QVBoxLayout(central)

        self.dropShadowFrame = QtWidgets.QFrame()
        self.dropShadowFrame.setObjectName("card")
        outer.addWidget(self.dropShadowFrame)
        box = QtWidgets.QVBoxLayout(self.dropShadowFrame)
        box.setContentsMargins(44, 44, 44, 24)

        title = QtWidgets.QLabel("Jarvis")
        title.setObjectName("title")
        box.addWidget(title)
        box.addWidget(QtWidgets.QLabel("Desktop voice assistant"))
        box.addStretch()

        self.progressBar = QtWidgets.QProgressBar()
        self.progressBar.setTextVisible(False)
        self.progressBar.setFixedHeight(4)
        box.addWidget(self.progressBar)
        box.addSpacing(18)
        box.addWidget(QtWidgets.QLabel(
            "Built by Raman Kumar Yadav"))