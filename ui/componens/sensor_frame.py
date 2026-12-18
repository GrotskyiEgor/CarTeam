from PyQt6 import QtCore, QtWidgets

from componens.base_frame import BaseCard
from ui.componens.lable import Label


class SensorCard(BaseCard):
    def __init__(self, text, parent=None):
        super().__init__(text, parent)

        self.smal_lable =Label