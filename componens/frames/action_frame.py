from PyQt6 import QtCore, QtWidgets

from componens.frames.base_frame import BaseCard
from componens.lable import Label


class ActionCard(BaseCard):
    def __init__(self, text, parent=None):
        super().__init__(text, parent)

        # self.smal_lable = Label()