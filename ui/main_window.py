import sys
import PyQt6
from PyQt6 import QtCore

from componens.frames.action_frame import ActionCard
from componens.header import Header 
from componens.frames.base_frame import BaseCard
from componens.frames.speed_frame import SpeedCard
from componens.frames.sensor_frame import SensorCard
from componens.frames.start_card import StartCard
from PyQt6 import QtWidgets

app = QtWidgets.QApplication(sys.argv)

window = QtWidgets.QMainWindow()
window.setWindowTitle("RC BOLID CONTROL")
window.setGeometry(100, 100, 1280, 720)

central_widget = QtWidgets.QWidget()
window.setCentralWidget(central_widget)

central_widget = QtWidgets.QWidget()
central_widget.setAttribute(QtCore.Qt.WidgetAttribute.WA_StyledBackground, True)
central_widget.setObjectName("CentralWidget")

central_widget.setStyleSheet("""
    QWidget#CentralWidget {
        background-color: #020E26;
    }
""")

window.setCentralWidget(central_widget)

layout = QtWidgets.QVBoxLayout(central_widget)
layout.setContentsMargins(0, 0, 0, 0)

header = Header(window)
layout.addWidget(header)

map_card = BaseCard("Карта траси")
map_card.set_background_image("images/background.png")

events_card = ActionCard("Події")

speed_card = SpeedCard("Швидкість")

sensors_card = SensorCard("5 датчиків відстані")

start_card = StartCard()

bottom_left = QtWidgets.QHBoxLayout()
bottom_left.setSpacing(14)
bottom_left.addWidget(start_card, 405)
bottom_left.addWidget(sensors_card, 484)

left_column = QtWidgets.QVBoxLayout()
left_column.setSpacing(14)
left_column.addWidget(map_card, 356)
left_column.addLayout(bottom_left, 273)

right_column = QtWidgets.QVBoxLayout()
right_column.setSpacing(14)
right_column.addWidget(speed_card, 296)
right_column.addWidget(events_card, 335)

content = QtWidgets.QHBoxLayout()
content.setContentsMargins(14, 12, 14, 14)
content.setSpacing(14)
content.addLayout(left_column, 907)
content.addLayout(right_column, 322)

layout.addLayout(content, stretch=1)
