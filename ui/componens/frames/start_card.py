from PyQt6 import QtCore, QtWidgets
from ui.componens.frames.base_frame import BaseCard


class StartCard(BaseCard):
    def __init__(self, parent=None):
        super().__init__("Стартова послідовність", parent)

        status_box = QtWidgets.QFrame()
        status_box.setObjectName("StatusBox")
        status_box.setStyleSheet("""
            QFrame#StatusBox {
                background-color: #061A34;
                border: 1px solid #104579;
                border-radius: 8px;
            }
        """)

        status_layout = QtWidgets.QHBoxLayout(status_box)
        status_layout.setContentsMargins(12, 12, 12, 12)
        
        checks_layout = QtWidgets.QVBoxLayout()
        checks_layout.setSpacing(12)

        for text in ["Зв'язок стабільний", "Датчики готові", "Траса вільна"]:
            item = QtWidgets.QLabel(
                f"<span style='color: #17ED99; font-weight: bold;'>✔</span>"
                f"&nbsp;&nbsp;<span style='color: #F6F7FF;'>{text}</span>"
            )
            item.setStyleSheet("font-size: 16px; background: transparent; border: none;")
            checks_layout.addWidget(item)
        
        self.timer_label = QtWidgets.QLabel("00:00")
        self.timer_label.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.timer_label.setStyleSheet("""
            QLabel {
                color: #FF5A1F;
                font-size: 64px;
                font-weight: bold;
                background: transparent;
                border: none;
            }
        """)
        status_layout.addLayout(checks_layout)
        status_layout.addStretch()
        status_layout.addWidget(self.timer_label)

        self.main_layout.addWidget(status_box, stretch=1)
        
        self.start_btn = self._make_button(
            "▶  ЗАПУСТИТИ БОЛІД", "#FF5A14", "#FF7436", "#E04A0C"
        )
        self.main_layout.addWidget(self.start_btn)

        self.stop_btn = self._make_button(
            "■  АВАРІЙНА ЗУПИНКА", "#F0303A", "#FF4954", "#D2232D"
        )

        self.main_layout.addWidget(self.stop_btn)

        mode_layout = QtWidgets.QHBoxLayout()
        mode_layout.setSpacing(14)

        mode_title = QtWidgets.QLabel("Режим:")
        mode_title.setStyleSheet("color: #AEC8ED; font-size: 16px; background: transparent; border: none;")

        self.rb_manual = QtWidgets.QRadioButton("Ручний")
        self.rb_auto = QtWidgets.QRadioButton("Авто")
        self.rb_auto.setChecked(True)

        radio_style = """
            QRadioButton {
                color: #E2E8F0;
                font-size: 16px;
                spacing: 6px;
                background: transparent;
            }
            
            QRadioButton::indicator {
                width: 14px;
                height: 14px;
                border-radius: 8px;
                border: 2px solid #AEC8ED;
                background-color: transparent;
            }

            QRadioButton::indicator:checked {
                border: 2px solid #2688FF;
                background-color: #2688FF;
            }
        """
        self.rb_manual.setStyleSheet(radio_style)
        self.rb_auto.setStyleSheet(radio_style)

        mode_layout.addWidget(mode_title)
        mode_layout.addWidget(self.rb_manual)
        mode_layout.addWidget(self.rb_auto)
        mode_layout.addStretch()

        self.main_layout.addLayout(mode_layout)
        
        self._elapsed = QtCore.QElapsedTimer()
        self._tick = QtCore.QTimer(self)
        self._tick.setInterval(100)
        self._tick.timeout.connect(self._update_label)

        self.start_btn.clicked.connect(self.start_timer)
        self.stop_btn.clicked.connect(self.stop_timer)

    def _make_button(self, text, color, hover, pressed):
        button = QtWidgets.QPushButton(text)
        button.setMinimumHeight(44)
        button.setCursor(QtCore.Qt.CursorShape.PointingHandCursor)
        button.setStyleSheet(f"""
            QPushButton {{
                color: white;
                background-color: {color};
                border: none;
                border-radius: 8px;
                font-size: 16px;
                font-weight: bold;
            }}

            QPushButton:hover {{
                background-color: {hover};
            }}

            QPushButton:pressed {{
                background-color: {pressed};
            }}
        """)
        return button

    def start_timer(self):
        if self._tick.isActive():
            return

        self._elapsed.start()
        self._update_label()
        self._tick.start()

    def stop_timer(self):
        if not self._tick.isActive():
            return

        self._update_label()
        self._tick.stop()

    def _update_label(self):
        seconds = self._elapsed.elapsed() // 1000
        minutes, seconds = divmod(seconds, 60)
        self.timer_label.setText(f"{minutes:02d}:{seconds:02d}")
