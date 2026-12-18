import html

from PyQt6 import QtCore, QtWidgets

from ui.componens.frames.base_frame import BaseCard
from ui.componens.image import ImageLabel
from ui.componens.lable import Label
from ui.componens.paths import resource_path
from ui.componens.sensor_block import (SensorBlock, COLOR_GOOD, COLOR_WARNING, COLOR_DANGER)

SENSOR_NAMES = [
    ("S1", "Передній лівий"),
    ("S2", "Передній центр"),
    ("S3", "Передній правий"),
    ("S4", "Лівий бік"),
    ("S5", "Правий бік"),
]


class SensorCard(BaseCard):
    def __init__(self, text, parent=None):
        super().__init__(text, parent)

        self.main_layout.setSpacing(6)

        self.smal_lable = Label(
            "Відстань до перешкод у реальному часі", self, 14, color="#AEC8ED"
        )
        
        self.smal_lable.setObjectName("SmallLable")
        self.main_layout.addWidget(
            self.smal_lable,
            alignment=QtCore.Qt.AlignmentFlag.AlignLeft | QtCore.Qt.AlignmentFlag.AlignTop,
        )

        self.sensors = [SensorBlock(code, name) for code, name in SENSOR_NAMES]

        car = ImageLabel(self, keep_aspect=True)
        car.set_image(resource_path("images", "sensors.png"))
        self.car_image = car

        grid = QtWidgets.QGridLayout()
        grid.setHorizontalSpacing(8)
        grid.setVerticalSpacing(6)

        center = QtCore.Qt.AlignmentFlag.AlignVCenter
        grid.addWidget(self.sensors[0], 0, 0)
        grid.addWidget(self.sensors[1], 0, 1)
        grid.addWidget(self.sensors[2], 0, 2)
        grid.addWidget(self.sensors[3], 1, 0, alignment=center)
        grid.addWidget(car, 1, 1)
        grid.addWidget(self.sensors[4], 1, 2, alignment=center)

        for column in range(3):
            grid.setColumnStretch(column, 1)
        grid.setRowStretch(1, 1)

        self.main_layout.addLayout(grid, stretch=1)

        legend = QtWidgets.QHBoxLayout()
        for color, text_ in (
            (COLOR_GOOD, "> 1 м"),
            (COLOR_WARNING, "0.5 – 1 м"),
            (COLOR_DANGER, "< 0.5 м"),
        ):
            legend.addStretch()
            legend.addWidget(self._legend_item(color, text_))
        legend.addStretch()
        self.main_layout.addLayout(legend)

    def _legend_item(self, color, text):
        label = QtWidgets.QLabel(
            f"<span style='color: {color}; font-size: 16px;'>●</span>"
            f"&nbsp;&nbsp;<span style='color: #F6F7FF;'>{html.escape(text)}</span>"
        )

        label.setStyleSheet("font-size: 13px; background: transparent; border: none;")
        return label

    def set_sensor(self, number, meters):
        if not 1 <= number <= len(self.sensors):
            raise ValueError("Номер датчика должен быть от 1 до 5")
        
        self.sensors[number - 1].set_value(meters)

    def set_sensors(self, s1, s2, s3, s4, s5):
        for number, value in enumerate((s1, s2, s3, s4, s5), start=1):
            self.set_sensor(number, value)
