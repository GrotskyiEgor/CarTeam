from PyQt6 import QtCore, QtGui, QtWidgets


class BatteryWidget(QtWidgets.QWidget):
    def __init__(self, value=100, parent=None):
        super().__init__(parent)
        self._value = 0
        self.setFixedSize(38, 18)
        self.set_value(value)

    def value(self):
        return self._value

    def set_value(self, value):
        self._value = max(0, min(100, int(value)))
        self.update()

    def _color(self):
        if self._value >= 50:
            return QtGui.QColor("#17ED99")
        if self._value >= 20:
            return QtGui.QColor("#FFD23B")
        return QtGui.QColor("#F5233B")

    def paintEvent(self, event):
        painter = QtGui.QPainter(self)
        painter.setRenderHint(QtGui.QPainter.RenderHint.Antialiasing)

        color = self._color()
        body = QtCore.QRectF(1, 1, self.width() - 5, self.height() - 2)

        painter.setPen(QtGui.QPen(color, 1.5))
        painter.setBrush(QtCore.Qt.BrushStyle.NoBrush)
        painter.drawRoundedRect(body, 3, 3)

        painter.setPen(QtCore.Qt.PenStyle.NoPen)
        painter.setBrush(color)
        painter.drawRoundedRect(
            QtCore.QRectF(self.width() - 3, self.height() / 2 - 3, 3, 6), 1, 1
        )

        inner = body.adjusted(3, 3, -3, -3)
        fill_width = inner.width() * self._value / 100
        if fill_width > 0:
            painter.drawRoundedRect(
                QtCore.QRectF(inner.left(), inner.top(), fill_width, inner.height()),
                1.5, 1.5
            )
