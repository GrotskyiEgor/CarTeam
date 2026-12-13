
from PyQt6 import QtCore, QtGui
from PyQt6.QtGui import QPixmap
from PyQt6.QtWidgets import ( QLabel, QFrame, QVBoxLayout, QSizePolicy)

class ImageLabel(QLabel):
    def __init__(self, parent=None):
        super().__init__(parent)

        self._pixmap = None
        self._cache = None
        self._cache_key = None

        self.setSizePolicy(
            QSizePolicy.Policy.Ignored,
            QSizePolicy.Policy.Ignored
        )

        self.setMinimumSize(0, 0)

        self.setStyleSheet("""
            background-color: transparent;
            border: none;
        """)

    def set_image(self, image_path):
        pixmap = QPixmap(image_path)

        if pixmap.isNull():
            print(f"Не удалось загрузить изображение: {image_path}")
            return

        self._pixmap = pixmap
        self._cache = None
        self._cache_key = None
        self.update()

    def paintEvent(self, event):
        super().paintEvent(event)

        if self._pixmap is None:
            return

        dpr = self.devicePixelRatioF()
        width = max(1, int(self.width() * dpr))
        height = max(1, int(self.height() * dpr))

        if self._cache is None or self._cache_key != (width, height):
            scaled = self._pixmap.scaled(
                QtCore.QSize(width, height),
                QtCore.Qt.AspectRatioMode.IgnoreAspectRatio,
                QtCore.Qt.TransformationMode.SmoothTransformation
            )
            scaled.setDevicePixelRatio(dpr)
            self._cache = scaled
            self._cache_key = (width, height)

        painter = QtGui.QPainter(self)
        painter.setRenderHint(
            QtGui.QPainter.RenderHint.SmoothPixmapTransform
        )
        painter.drawPixmap(0, 0, self._cache)
