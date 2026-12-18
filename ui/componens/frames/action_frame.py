from PyQt6 import QtCore, QtWidgets

from ui.componens.frames.base_frame import BaseCard


class ActionCard(BaseCard):
    def __init__(self, text, parent=None):
        super().__init__(text, parent)

        box = QtWidgets.QFrame()
        box.setObjectName("EventsBox")
        box.setStyleSheet("""
            QFrame#EventsBox {
                background-color: #061A34;
                border: 1px solid #104579;
                border-radius: 8px;
            }
        """)

        box_layout = QtWidgets.QVBoxLayout(box)
        box_layout.setContentsMargins(6, 4, 6, 4)

        self.scroll = QtWidgets.QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setFrameShape(QtWidgets.QFrame.Shape.NoFrame)
        self.scroll.setHorizontalScrollBarPolicy(
            QtCore.Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )
        self.scroll.setStyleSheet("""
            QScrollArea { background: transparent; border: none; }
            QScrollBar:vertical {
                background: transparent; width: 6px; margin: 0;
            }

            QScrollBar::handle:vertical {
                background: #104579; border-radius: 3px; min-height: 24px;
            }

            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                height: 0;
            }

            QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {
                background: transparent;
            }
        """)

        container = QtWidgets.QWidget()
        container.setObjectName("EventsContainer")
        container.setAttribute(QtCore.Qt.WidgetAttribute.WA_StyledBackground, True)
        container.setStyleSheet("QWidget#EventsContainer { background: transparent; }")

        self.events_layout = QtWidgets.QVBoxLayout(container)
        self.events_layout.setContentsMargins(0, 0, 4, 0)
        self.events_layout.setSpacing(0)
        self.events_layout.addStretch()

        self.scroll.setWidget(container)
        box_layout.addWidget(self.scroll)
        self.main_layout.addWidget(box, stretch=1)

        self.journal_btn = QtWidgets.QPushButton("Відкрити журнал  →")
        self.journal_btn.setMinimumHeight(40)
        self.journal_btn.setCursor(QtCore.Qt.CursorShape.PointingHandCursor)
        self.journal_btn.setStyleSheet("""
            QPushButton {
                color: #F6F7FF;
                background: transparent;
                border: 1px solid #70ACFF;
                border-radius: 8px;
                font-size: 15px;
                font-weight: bold;
            }
            QPushButton:hover { background-color: #0B2A52; }
        """)
        self.main_layout.addWidget(self.journal_btn)

    def add_event(self, text, time=None):
        if time is None:
            time = QtCore.QTime.currentTime().toString("HH:mm:ss")

        row = QtWidgets.QFrame()
        row.setObjectName("EventRow")
        row.setStyleSheet("""
            QFrame#EventRow {
                background: transparent;
                border: none;
                border-bottom: 1px solid #0E2F55;
            }
            
            QLabel { background: transparent; border: none; }
        """)

        layout = QtWidgets.QHBoxLayout(row)
        layout.setContentsMargins(6, 9, 6, 9)
        layout.setSpacing(10)

        dot = QtWidgets.QLabel("●")
        dot.setStyleSheet("color: #17ED99; font-size: 14px;")

        time_label = QtWidgets.QLabel(time)
        time_label.setStyleSheet("color: #AEC8ED; font-size: 13px;")

        text_label = QtWidgets.QLabel(text)
        text_label.setWordWrap(True)
        text_label.setStyleSheet("color: #F6F7FF; font-size: 13px;")

        layout.addWidget(dot)
        layout.addWidget(time_label)
        layout.addWidget(text_label, stretch=1)

        self.events_layout.insertWidget(0, row)
        self.scroll.verticalScrollBar().setValue(0)
        return row
