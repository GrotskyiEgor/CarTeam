from PyQt6 import QtCore, QtWidgets


class LiveBadge(QtWidgets.QLabel):
    changed = QtCore.pyqtSignal()

    def __init__(self, with_time=False, parent=None):
        super().__init__(parent)
        self._with_time = with_time

        self.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.setStyleSheet("""
            QLabel {
                color: #17ED99;
                background-color: #052B33;
                border: 1px solid #17ED99;
                border-radius: 6px;
                padding: 3px 9px;
                font-size: 12px;
                font-weight: bold;
            }
        """)

        if with_time:
            self._timer = QtCore.QTimer(self)
            self._timer.timeout.connect(self.update_text)
            self._timer.start(1000)

        self.update_text()

    def update_text(self):
        if self._with_time:
            now = QtCore.QTime.currentTime().toString("HH:mm:ss")
            self.setText(f"●  LIVE · {now}")
        else:
            self.setText("●  LIVE")
        self.adjustSize()
        self.changed.emit()
