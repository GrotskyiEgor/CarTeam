
from PyQt6 import QtCore, QtGui, QtWidgets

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
            color: #AFC1D8;
            font-size: 14px;
            background: transparent;
        """)

        layout.addWidget(self.subtitle)

        self.bolid_select = QtWidgets.QComboBox()
        self.bolid_select.addItems([
            "BOLID-01",
            "BOLID-02",
            "BOLID-03"
        ])

        self.bolid_select.setFixedSize(145, 34)
        self.bolid_select.setStyleSheet("""
            QComboBox {
                color: white;
                background-color: #071B3A;
                border: 1px solid #163058;
                border-radius: 6px;
                padding-left: 8px;
                font-size: 14px;
            }

            QComboBox::drop-down {
                border: none;
                width: 22px;
            }

            QComboBox QAbstractItemView {
                color: white;
                background-color: #071B3A;
                selection-background-color: #163058;
                border: 1px solid #163058;
            }
        """)

        layout.addWidget(self.bolid_select)
        self.add_separator(layout)

        self.connection_status = QtWidgets.QLabel()
        self.connection_status.setAlignment(
            QtCore.Qt.AlignmentFlag.AlignCenter
        )

        self.connection_status.setFixedHeight(30)
        layout.addWidget(self.connection_status)
        self.set_connected(False)

        layout.addStretch()


        self.time = QtWidgets.QLabel("00:00:00")
        self.time.setStyleSheet("""
            color: white;
            font-size: 15px;
            background: transparent;
        """)

        layout.addWidget(self.time)
        self.add_separator(layout)

        self.settings_btn = QtWidgets.QPushButton("⚙")
        self.settings_btn.setFixedSize(36, 36)
        self.settings_btn.setCursor(
            QtCore.Qt.CursorShape.PointingHandCursor
        )

        self.settings_btn.setStyleSheet("""
            QPushButton {
                color: #D5E2F5;
                background: transparent;
                border: none;
                font-size: 23px;
            }

            QPushButton:hover {
                color: #00DFA0;
            }
        """)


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
                color: #00DFA0;
            }
        """)

        self.fullscreen_btn.clicked.connect(self.full_screen)
        layout.addWidget(self.fullscreen_btn)

        self.timer = QtCore.QTimer(self)
        self.timer.timeout.connect(self.update_time)
        self.timer.start(1000)

        self.update_time()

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
            color = "#00E69A"
            background = "rgba(0, 230, 154, 25)"
            text = "● Підключено"
        else:
            color = "#FF5964"
            background = "rgba(255, 89, 100, 25)"
            text = "● Відключено"

        self.connection_status.setText(text)
        self.connection_status.setStyleSheet(f"""
            QLabel {{
                color: {color};
                background-color: {background};
                border: 1px solid {color};
                border-radius: 5px;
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
