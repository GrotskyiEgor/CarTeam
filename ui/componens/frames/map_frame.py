from PyQt6 import QtCore

from ui.componens.frames.base_frame import BaseCard
from ui.componens.live_badge import LiveBadge


class MapCard(BaseCard):
    def __init__(self, text="Карта траси", parent=None):
        super().__init__(text, parent)

        self.live_badge = LiveBadge(with_time=False)
        self.add_title_widget(self.live_badge)

        self.live_time = None

    def set_background_image(self, image_path, keep_aspect=False, border=True):
        super().set_background_image(image_path, keep_aspect, border)

        if self.live_time is None and self.image_frame is not None:
            self.live_time = LiveBadge(with_time=True, parent=self.image_frame)
            self.live_time.changed.connect(self._place_live_time)
            self.live_time.raise_()
            self.image_frame.installEventFilter(self)
            self._place_live_time()

    def eventFilter(self, obj, event):
        if obj is self.image_frame and event.type() in (
            QtCore.QEvent.Type.Resize,
            QtCore.QEvent.Type.Show,
        ):
            self._place_live_time()
        return super().eventFilter(obj, event)

    def _place_live_time(self):
        if self.live_time is None:
            return
        self.live_time.adjustSize()
        margin = 12
        self.live_time.move(
            self.image_frame.width() - self.live_time.width() - margin,
            self.image_frame.height() - self.live_time.height() - margin,
        )
