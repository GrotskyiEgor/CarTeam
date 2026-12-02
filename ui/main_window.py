import sys
import PyQt6
from PyQt6 import QtCore

from componens.header import Header 
from componens.base_frame import BaseCard
from PyQt6 import QtWidgets

app = QtWidgets.QApplication(sys.argv)

window = QtWidgets.QMainWindow()
window.setWindowTitle("RC BOLID CONTROL")
window.setGeometry(100, 100, 800, 600)

central_widget = QtWidgets.QWidget()
window.setCentralWidget(central_widget)

central_widget = QtWidgets.QWidget()
central_widget.setAttribute(QtCore.Qt.WidgetAttribute.WA_StyledBackground, True)
central_widget.setStyleSheet("""
    QWidget {
        background-color: #D8ECFF;
    }
""")

window.setCentralWidget(central_widget)

layout = QtWidgets.QVBoxLayout(central_widget)
layout.setContentsMargins(0, 0, 0, 0)

header = Header(window)
layout.addWidget(header)

grid = QtWidgets.QGridLayout()
grid.setContentsMargins(10, 10, 10, 10)
grid.setSpacing(12)


grid.addWidget(BaseCard("Карта траси"), 0, 0, 1 ,2)
grid.addWidget(BaseCard("Швидкість"), 0, 2, 1, 1)
grid.addWidget(BaseCard("Стартова послідовність"), 1, 0, 1, 1)
grid.addWidget(BaseCard("5 датчиків відстані")), 1, 1, 1, 1
grid.addWidget(BaseCard("Події")), 1, 2, 1, 1


grid.setRowStretch(0, 3)
grid.setRowStretch(1, 2)
grid.setColumnStretch(1, 1)
grid.setColumnStretch(2, 1)

layout.addLayout(grid, stretch=1)