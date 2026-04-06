from PyQt5 import QtWidgets
import sys
from crawler import crawl
from auth import login
from idor_engine import scan

class Window(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("IDOR Hunter Pro")
        layout = QtWidgets.QVBoxLayout()

        self.url = QtWidgets.QLineEdit()
        self.scan = QtWidgets.QPushButton("Start Scan")
        self.output = QtWidgets.QTextEdit()

        layout.addWidget(self.url)
        layout.addWidget(self.scan)
        layout.addWidget(self.output)

        self.setLayout(layout)

        self.scan.clicked.connect(self.run)

    def run(self):
        session = login(None)
        endpoints = crawl(self.url.text(), session)
        results = scan(endpoints, session)
        self.output.setText(str(results))

app = QtWidgets.QApplication(sys.argv)
window = Window()
window.show()
sys.exit(app.exec_())