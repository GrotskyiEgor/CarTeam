from PyQt6 import QtCore, QtWidgets

from componens.frames.base_frame import BaseCard
from componens.lable import Label


class SensorCard(BaseCard):
    def __init__(self, text, parent=None):
        super().__init__(text, parent)

        self.smal_lable = Label("Відстань до перешкод у реальному часі", self, 16 )
        self.smal_lable.setObjectName("SmallLable")
        
        self.setStyleSheet("""
            QFrame#BaseCard {
                background-color: red;
                border: 1px solid #163058;
                border-radius: 10px;
            }
        """)

        self.main_layout.addWidget(
            self.smal_lable,
            alignment=QtCore.Qt.AlignmentFlag.AlignLeft | QtCore.Qt.AlignmentFlag.AlignTop,
        )

