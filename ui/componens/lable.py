from PyQt6 import QtWidgets

class Label(QtWidgets.QLabel):
    def __init__(self, text, parent = None, font_size=20, font_weight="normal", color="#FFFFFF", background_color="transparent"):
        super().__init__(text, parent)
        
        self.setStyleSheet(f"""
            QLabel {{
                font-family: Arial, sans-serif;
                font-size: {font_size}px;
                font-weight: {font_weight};
                color: {color};
                background-color: {background_color};
            }}
        """)