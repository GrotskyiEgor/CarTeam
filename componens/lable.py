from PyQt6 import QtWidgets

class Label(QtWidgets.QLabel):
    def __init__(self, text, parent = None):
        super().__init__(text, parent)
        
        self.setStyleSheet("""
        QLabel {
            font-family: Arial, sans-serif;
            font-size: 20px;
            font-weight: bold;
            color: #FFFFFF;
            background-color: #071946;
        }
        """)
        

