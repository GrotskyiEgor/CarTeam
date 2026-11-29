import sys
import PyQt6

from componens.header import Header 
from componens.base_frame import BaseCard
from PyQt6 import QtWidgets

app = QtWidgets.QApplication(sys.argv)

window = QtWidgets.QMainWindow()
window.setWindowTitle("RC BOLID CONTROL")
window.setGeometry(100, 100, 800, 600)

central_widget = QtWidgets.QWidget()
window.setCentralWidget(central_widget)

layout = QtWidgets.QVBoxLayout(central_widget)
layout.setContentsMargins(0, 0, 0, 0)

header = Header()
layout.addWidget(header)

# base_frame = QtWidgets.QVBoxLayout(central_widget)
layout.addWidget(BaseCard("Карта траси"))
layout.addWidget(BaseCard("Швидкість"))
layout.addWidget(BaseCard("Стартова послідовність"))
layout.addWidget(BaseCard("5 датчиків відстані"))
layout.addWidget(BaseCard("Події"))

# layout.addWidget(layout, stretch=90)