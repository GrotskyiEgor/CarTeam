
from PyQt6 import QtCore, QtGui
from PyQt6.QtGui import QPixmap
from PyQt6.QtWidgets import ( QLabel, QFrame, QVBoxLayout, QSizePolicy)

from componens.image import ImageLabel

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

        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(10, 10, 10, 10)
        self.main_layout.setSpacing(8)
        # self.main_layout.setObjectName("MainLayout")
        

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

        self.main_layout.addWidget(self.title_label)

    def set_background_image(self, image_path):
        self.image_frame = QFrame(self)
        self.image_frame.setObjectName("ImageFrame")
        self.image_frame.setStyleSheet(f"""
            QFrame#ImageFrame {{
                background-color: #04142A;
                border: 1px solid #104579;
                border-radius: 9px;
                padding: 0px;
            }}
        """)     
        frame_layout = QVBoxLayout(self.image_frame)
        frame_layout.setContentsMargins(8, 8, 8, 8)
        
        self.content = ImageLabel(self.image_frame)
        self.content.set_image(image_path)
        frame_layout.addWidget(self.content)
        
        self.main_layout.addWidget(
            self.image_frame,
            stretch=1
        )
