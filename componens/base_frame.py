from PyQt6 import QtCore
from PyQt6.QtGui import QPixmap
from PyQt6.QtWidgets import (QLabel, QFrame, QVBoxLayout)

class BaseCard(QFrame):
    def __init__(self,  title_text: str, parent=None):
        super().__init__(parent)
        self.setProperty("class", "Card")
        
        self.setStyleSheet(f"""
            BaseCard {{
                background-color: black;
                border: 1px solid #1E2D3D;
                border-radius: 10px;
                width: 80px;
                height: 80px;
            }}
        """)
        
        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(1, 12, 14, 14)
        self.main_layout.setSpacing(10)
        
        
        self.title_label = QLabel(title_text)
        self.title_label.setProperty("class", "CardTitle")
        self.title_label.setStyleSheet("color: #FFFFFF; font-size: 16px; font-weight: bold;")
        self.main_layout.addWidget(self.title_label)

    def set_image(self, image_path, width, height):
        pixmap = QPixmap(image_path)
        
        scaled_pixmap = pixmap.scaled(
            width, 
            height, 
            QtCore.Qt.AspectRatioMode.IgnoreAspectRatio, 
            QtCore.Qt.TransformationMode.SmoothTransformation
        )
        
        self.setPixmap(scaled_pixmap)
