
from PyQt6 import QtCore
from PyQt6.QtWidgets import QLabel, QFrame, QVBoxLayout, QHBoxLayout

from ui.componens.image import ImageLabel


class BaseCard(QFrame):
    def __init__(self, title_text: str, parent=None):
        super().__init__(parent)

        self.setObjectName("BaseCard")

        self.setStyleSheet("""
            QFrame#BaseCard {
                background-color: #031834;
                border: 1px solid #163058;
                border-radius: 10px;
            }
        """)

        self.image_frame = None
        self.content = None

        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(10, 10, 10, 10)
        self.main_layout.setSpacing(8)

        self.title_label = QLabel(title_text)

        self.title_label.setAlignment(
            QtCore.Qt.AlignmentFlag.AlignLeft |
            QtCore.Qt.AlignmentFlag.AlignTop
        )

        self.title_label.setStyleSheet("""
            QLabel {
                color: white;
                font-size: 20px;
                font-weight: bold;
                background-color: transparent;
                border: none;
            }
        """)

        self.title_row = QHBoxLayout()
        self.title_row.setSpacing(10)
        self.title_row.addWidget(self.title_label)
        self.title_row.addStretch()
        self.main_layout.addLayout(self.title_row)

    def add_title_widget(self, widget):
        self.title_row.insertWidget(self.title_row.count() - 1, widget)

    def set_background_image(self, image_path, keep_aspect=False, border=True):
        if self.content is not None:
            self.content.set_image(image_path)
            return

        border_css = "1px solid #104579" if border else "none"

        self.image_frame = QFrame(self)
        self.image_frame.setObjectName("ImageFrame")
        self.image_frame.setStyleSheet(f"""
            QFrame#ImageFrame {{
                background-color: #04142A;
                border: {border_css};
                border-radius: 9px;
            }}
        """)

        frame_layout = QVBoxLayout(self.image_frame)
        frame_layout.setContentsMargins(8, 8, 8, 8)

        self.content = ImageLabel(self.image_frame, keep_aspect=keep_aspect)
        self.content.set_image(image_path)
        frame_layout.addWidget(self.content)

        self.main_layout.addWidget(self.image_frame, stretch=1)
