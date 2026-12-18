
from PyQt6 import QtCore, QtGui, QtWidgets

from ui.componens.battery import BatteryWidget
from ui.componens.paths import resource_path


class Header(QtWidgets.QWidget):
    def __init__(self, window):
        super().__init__(window)

        self.WINDOW = window
        self.setFixedHeight(60)

        self.setAttribute(
            QtCore.Qt.WidgetAttribute.WA_StyledBackground,
            True
        )

        self.setObjectName("Header")
        self.setStyleSheet("""
            QWidget#Header {
                background-color: #051530;
            }
        """)

        layout = QtWidgets.QHBoxLayout(self)
        layout.setContentsMargins(22, 0, 22, 0)
        layout.setSpacing(13)

        self.title = QtWidgets.QLabel("RC BOLID CONTROL")
        self.title.setStyleSheet("""
            color: white;
            font-size: 23px;
            font-weight: bold;
            background: transparent;
        """)

        layout.addWidget(self.title)
        self.add_separator(layout)

        self.subtitle = QtWidgets.QLabel("Моніторинг і запуск")
        self.subtitle.setStyleSheet("""
            color: #AEC8ED;
            font-size: 14px;
            background: transparent;
        """)

        layout.addWidget(self.subtitle)
        self.add_separator(layout)

        self.connection_status = QtWidgets.QLabel()
        self.connection_status.setAlignment(
            QtCore.Qt.AlignmentFlag.AlignCenter
        )

        self.connection_status.setFixedHeight(30)
        layout.addWidget(self.connection_status)
        self.set_connected(False)

        layout.addStretch()

        self.battery = BatteryWidget(100)
        layout.addWidget(self.battery)

        self.battery_procent = QtWidgets.QLabel("100%")
        self.battery_procent.setStyleSheet("""
            color: #F6F7FF;
            font-size: 15px;
            font-weight: bold;
            background: transparent;
        """)
        layout.addWidget(self.battery_procent)
        self.add_separator(layout)

        self.time = QtWidgets.QLabel("00:00:00")
        self.time.setStyleSheet("""
            color: #F6F7FF;
            font-size: 15px;
            font-weight: bold;
            background: transparent;
        """)

        layout.addWidget(self.time)
        self.add_separator(layout)

        self.settings_btn = QtWidgets.QPushButton()
        self.settings_btn.setFixedSize(36, 36)
        self.settings_btn.setIcon(
            QtGui.QIcon(resource_path("images", "settings.png"))
        )
        self.settings_btn.setIconSize(QtCore.QSize(26, 26))
        self.settings_btn.setCursor(
            QtCore.Qt.CursorShape.PointingHandCursor
        )

        self.settings_btn.setStyleSheet("""
            QPushButton {
                background: transparent;
                border: none;
                border-radius: 8px;
            }

            QPushButton:hover {
                background-color: #0B2A52;
            }
        """)
        layout.addWidget(self.settings_btn)

        self.fullscreen_btn = QtWidgets.QPushButton("⛶")
        self.fullscreen_btn.setFixedSize(36, 36)
        self.fullscreen_btn.setCursor(
            QtCore.Qt.CursorShape.PointingHandCursor
        )

        self.fullscreen_btn.setStyleSheet("""
            QPushButton {
                color: white;
                background: transparent;
                border: none;
                font-size: 26px;
            }

            QPushButton:hover {
                color: #17ED99;
            }
        """)

        self.fullscreen_btn.clicked.connect(self.full_screen)
        layout.addWidget(self.fullscreen_btn)

        self.timer = QtCore.QTimer(self)
        self.timer.timeout.connect(self.update_time)
        self.timer.start(1000)

        self.update_time()
        self.set_battery(100)

    def add_separator(self, layout):
        separator = QtWidgets.QFrame()
        separator.setFixedSize(1, 22)
        separator.setStyleSheet("""
            background-color: #1E3A63;
            border: none;
        """)
        layout.addWidget(separator)

    def update_time(self):
        self.time.setText(
            QtCore.QTime.currentTime().toString("HH:mm:ss")
        )

    def set_connected(self, connected):
        if connected:
            color = "#17ED99"
            background = "rgba(23, 237, 153, 25)"
            text = "●  Підключено"
        else:
            color = "#F5233B"
            background = "rgba(245, 35, 59, 25)"
            text = "●  Відключено"

        self.connection_status.setText(text)
        self.connection_status.setStyleSheet(f"""
            QLabel {{
                color: {color};
                background-color: {background};
                border: 1px solid {color};
                border-radius: 8px;
                padding: 4px 9px;
                font-size: 13px;
                font-weight: bold;
            }}
        """)

    def set_battery(self, number):
        number = max(0, min(100, int(number)))
        self.battery.set_value(number)
        self.battery_procent.setText(f"{number}%")

    def full_screen(self):
        if self.WINDOW.isFullScreen():
            self.WINDOW.showNormal()
        else:
            self.WINDOW.showFullScreen()
