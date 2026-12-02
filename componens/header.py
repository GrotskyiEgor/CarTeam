from .lable import Label
from PyQt6 import QtWidgets, QtCore


class Header(QtWidgets.QWidget):
    def __init__(self, window):
        super().__init__(window)

        self.WINDOW = window
        
        self.setAttribute(QtCore.Qt.WidgetAttribute.WA_StyledBackground, True)
        self.setStyleSheet("""
            Header {
                background-color: #0B192C
            }           
        """)

        # 
        layout = QtWidgets.QHBoxLayout(self)

        self.battery_procent = Label("100%")
        self.battery_procent.setStyleSheet(
            "background: transparent; border: none; color: #FFFFFF;"
        )

        self.title = Label("RS BOLID CONTROL", self)
        self.title.setStyleSheet(
            "background: transparent; border: none; color: #FFFFFF;"
        )

        self.time = Label("00:00", self)
        self.time.setStyleSheet(
            "background: transparent; border: none; color: #FFFFFF;"
        )

        layout.addWidget(self.title, alignment=QtCore.Qt.AlignmentFlag.AlignLeft)
        layout.addStretch()
        layout.addWidget(self.battery_procent)
        layout.addWidget(self.time, alignment=QtCore.Qt.AlignmentFlag.AlignRight)
        
        self.update_time()
        self.timer = QtCore.QTimer(self)
        self.timer.timeout.connect(self.update_time)
        self.timer.start(1000)

        
        self.fullscreen_btn = QtWidgets.QPushButton("⛶", self)
        self.fullscreen_btn.setFixedSize(32, 32)
        self.fullscreen_btn.setCursor(QtCore.Qt.CursorShape.PointingHandCursor)
        self.fullscreen_btn.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                color: #FFFFFF;
                border: 1px solid #2A3F5F;
                border-radius: 6px;
                font-size: 16px;
            }
            QPushButton:hover {
                background-color: #162B47;
                border-color: #4A6FA5;
            }
        """)
        self.fullscreen_btn.clicked.connect(self.full_screen)
        layout.addWidget(self.fullscreen_btn)
        
    def update_time(self):
        current_time = QtCore.QTime.currentTime().toString("HH:mm:ss")
        self.time.setText(current_time)

    def full_screen(self):
        if self.WINDOW.isFullScreen():
            self.WINDOW.showNormal()
        else:
            self.WINDOW.showFullScreen()

    def set_battery(self, number):
        pass
    

