from .lable import Label
from PyQt6 import QtWidgets, QtCore


class Header(QtWidgets.QWidget):
    def __init__(self, ):
        super().__init__()
        
        layout = QtWidgets.QHBoxLayout(self)

        self.title = Label("RS BOLID CONTROL", self)
        self.time = Label("00:00", self)

        layout.addWidget(self.title, alignment=QtCore.Qt.AlignmentFlag.AlignLeft)
        layout.addStretch()
        layout.addWidget(self.time, alignment=QtCore.Qt.AlignmentFlag.AlignRight)
        
        

       

