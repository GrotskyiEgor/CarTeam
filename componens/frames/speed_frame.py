from PyQt6 import QtCore, QtWidgets
from componens.frames.base_frame import BaseCard


class SpeedCard(BaseCard):
    def __init__(self, text, parent=None):
        super().__init__(text, parent)

        status_box = QtWidgets.QFrame()
        status_box.setObjectName("StatusBox")
        status_box.setStyleSheet("""
            QFrame#StatusBox {
                background-color: #061A34;
                border: 1px solid #104579;
                border-radius: 8px;
            }
        """)

        status_layout = QtWidgets.QHBoxLayout(status_box)
        status_layout.setContentsMargins(12, 12, 12, 12)

        self.frame = QtWidgets.QFrame()
        self.frame.setObjectName("InnerFrame")
        self.frame.setStyleSheet("""
            QFrame#InnerFrame {
                background-color: red;
                border-radius: 10px;
            }
        """)

        status_layout.addWidget(self.frame)

        self.main_layout.addWidget(status_box, stretch=1)