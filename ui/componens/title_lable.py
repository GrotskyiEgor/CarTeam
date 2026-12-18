from PyQt6 import QtWidgets

class Label(QtWidgets.QLabel):
    def __init__(self, text, parent = None):
        super().__init__(text, parent)
