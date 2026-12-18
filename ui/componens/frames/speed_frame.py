from PyQt6 import QtCore, QtWidgets

from ui.componens.frames.base_frame import BaseCard
from ui.componens.paths import resource_path


class SpeedCard(BaseCard):
    def __init__(self, text, parent=None):
        super().__init__(text, parent)

        self.set_background_image(
            resource_path("images", "seed.png"), keep_aspect=True, border=False
        )

        status_box = QtWidgets.QFrame()
        status_box.setObjectName("StatusBox")
        status_box.setStyleSheet("""
            QFrame#StatusBox {
                background-color: #061A34;
                border: 1px solid #104579;
                border-radius: 8px;
            }
            
            QLabel { background: transparent; border: none; }
        """)

        status_layout = QtWidgets.QHBoxLayout(status_box)
        status_layout.setContentsMargins(12, 8, 12, 8)

        max_column = QtWidgets.QVBoxLayout()
        max_column.setSpacing(2)
        max_title = QtWidgets.QLabel("Максимальна")
        max_title.setStyleSheet("color: #AEC8ED; font-size: 13px;")
        self.max_label = QtWidgets.QLabel()
        self.max_label.setStyleSheet(
            "color: #FF591F; font-size: 22px; font-weight: bold;"
        )

        max_column.addWidget(max_title)
        max_column.addWidget(self.max_label)

        status_column = QtWidgets.QVBoxLayout()
        status_column.setSpacing(2)
        status_title = QtWidgets.QLabel("Статус")
        status_title.setStyleSheet("color: #AEC8ED; font-size: 13px;")
        self.status_label = QtWidgets.QLabel()
        status_column.addWidget(status_title)
        status_column.addWidget(self.status_label)

        status_layout.addLayout(max_column)
        status_layout.addStretch()
        status_layout.addLayout(status_column)
        status_layout.addStretch()

        self.main_layout.addWidget(status_box)

        self.set_max_speed(0)
        self.set_status("—")

    def set_max_speed(self, speed):
        self.max_label.setText(f"{speed:g} км/год")

    def set_status(self, text, color="#17ED99"):
        self.status_label.setText(
            f"<span style='color: {color};'>●</span>&nbsp;&nbsp;"
            f"<span style='color: {color};'>{text}</span>"
        )

        self.status_label.setStyleSheet("font-size: 22px; font-weight: bold;")
