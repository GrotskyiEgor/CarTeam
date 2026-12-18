import sys
import PyQt6
from PyQt6 import QtCore

from ui.componens.frames.action_frame import ActionCard
from ui.componens.header import Header 
from ui.componens.frames.map_frame import MapCard
from ui.componens.paths import resource_path
from ui.componens.frames.speed_frame import SpeedCard
from ui.componens.frames.sensor_frame import SensorCard
from ui.componens.frames.start_card import StartCard
from PyQt6 import QtWidgets


action_list = [
    ("17:14:31", "BOLID-01 онлайн"),
    ("17:14:38", "Камеру підключено"),
    ("17:14:43", "Калібрування завершено"),
    ("17:14:46", "Телеметрію активовано"),
]

app = QtWidgets.QApplication(sys.argv)

window = QtWidgets.QMainWindow()
window.setWindowTitle("RC BOLID CONTROL")
window.setGeometry(100, 100, 1280, 720)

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

map_card = MapCard("Карта траси")
map_card.set_background_image(resource_path("images", "background.png"))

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

header.set_connected(True)
header.set_battery(84)

sensors_card.set_sensors(1.42, 2.86, 0.94, 0.38, 1.18)

speed_card.set_max_speed(57)
speed_card.set_status("Рух")

for _time, _text in action_list:
    events_card.add_event(_text, _time)
