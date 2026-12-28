from PyQt5 import QtCore, QtGui, QtWidgets

STYLE = """
QMainWindow, QWidget#central { background: #12161c; }
QLabel#title { color: #e6e9ee; font: 600 22pt "Segoe UI"; }
QTextBrowser { background: transparent; border: none; color: #8b95a5; font: 11pt "Segoe UI"; }
QTextBrowser#response { background: #1b212a; border: 1px solid #2a323e; border-radius: 12px;
    padding: 24px; color: #e6e9ee; font: 18pt "Segoe UI"; }
QTextBrowser#status { color: #5b9dff; font: 600 12pt "Segoe UI"; }
QTextBrowser#clock { color: #e6e9ee; font: 16pt "Segoe UI"; }
QPushButton { min-width: 110px; padding: 10px 18px; border-radius: 8px;
    border: 1px solid #2a323e; background: transparent; color: #e6e9ee; font: 11pt "Segoe UI"; }
QPushButton:hover { background: #222a35; }
QPushButton#start { background: #5b9dff; border: none; color: #0d1420; font-weight: 600; }
QPushButton#start:hover { background: #7ab0ff; }
QPushButton:focus { border: 2px solid #b9d5ff; }
"""


class Ui_jarvisUi(object):
    def _text(self, name, height=None, align=QtCore.Qt.AlignLeft):
        box = QtWidgets.QTextBrowser(self.centralwidget)
        box.setObjectName(name)
        box.setVerticalScrollBarPolicy(QtCore.Qt.ScrollBarAlwaysOff)
        box.document().setDefaultTextOption(QtGui.QTextOption(align))
        if height:
            box.setFixedHeight(height)
        return box

    def setupUi(self, window):
        window.setWindowTitle("Jarvis")
        window.setWindowIcon(QtGui.QIcon("extrafiles/images/assistant2.png"))
        window.resize(900, 620)
        window.setMinimumSize(720, 500)
        window.setStyleSheet(STYLE)
        self.centralwidget = QtWidgets.QWidget(window)
        self.centralwidget.setObjectName("central")
        window.setCentralWidget(self.centralwidget)

        page = QtWidgets.QVBoxLayout(self.centralwidget)
        page.setContentsMargins(36, 28, 36, 28)
        page.setSpacing(16)

        header = QtWidgets.QHBoxLayout()
        title = QtWidgets.QLabel("Jarvis")
        title.setObjectName("title")
        header.addWidget(title)
        header.addStretch()
        clock = QtWidgets.QVBoxLayout()
        clock.setSpacing(0)
        self.textBrowser_4 = self._text("clock", 38, QtCore.Qt.AlignRight)  # time
        self.textBrowser_3 = self._text("date", 30, QtCore.Qt.AlignRight)   # date
        for box in (self.textBrowser_4, self.textBrowser_3):
            box.setFixedWidth(180)
            clock.addWidget(box)
        header.addLayout(clock)
        page.addLayout(header)

        self.textBrowser_5 = self._text("prompt", 34)   # hint line
        page.addWidget(self.textBrowser_5)
        self.textBrowser = self._text("response")       # conversation
        page.addWidget(self.textBrowser, 1)

        footer = QtWidgets.QHBoxLayout()
        self.textBrowser_2 = self._text("status", 36)   # status
        footer.addWidget(self.textBrowser_2, 1)
        self.pushButton_2 = QtWidgets.QPushButton("Exit")
        self.pushButton = QtWidgets.QPushButton("Start")
        self.pushButton.setObjectName("start")
        footer.addWidget(self.pushButton_2)
        footer.addWidget(self.pushButton)
        page.addLayout(footer)