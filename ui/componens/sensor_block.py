from PyQt6 import QtCore, QtWidgets

COLOR_GOOD = "#17ED99"   
COLOR_WARNING = "#FFD23B"
COLOR_DANGER = "#F5233B" 
COLOR_NONE = "#104579"   


def distance_color(meters):
    if meters is None:
        return COLOR_NONE
    if meters > 1:
        return COLOR_GOOD
    if meters >= 0.5:
        return COLOR_WARNING
    return COLOR_DANGER


class SensorBlock(QtWidgets.QFrame):
    def __init__(self, code, name, parent=None):
        super().__init__(parent)
        self.setObjectName("SensorBlock")
        self.setMinimumHeight(54)

        layout = QtWidgets.QVBoxLayout(self)
        layout.setContentsMargins(10, 5, 10, 5)
        layout.setSpacing(0)

        head = QtWidgets.QHBoxLayout()
        head.setSpacing(8)

        self.code_label = QtWidgets.QLabel(code)
        self.name_label = QtWidgets.QLabel(name)
        self.name_label.setStyleSheet(
            "color: #AEC8ED; font-size: 11px; background: transparent; border: none;"
        )

        head.addWidget(self.code_label)
        head.addWidget(self.name_label)
        head.addStretch()
        layout.addLayout(head)

        self.value_label = QtWidgets.QLabel()
        layout.addWidget(self.value_label)

        self._meters = None
        self.set_value(None)

    def value(self):
        return self._meters

    def set_value(self, meters):
        self._meters = None if meters is None else float(meters)
        color = distance_color(self._meters)
        text = "-- м" if self._meters is None else f"{self._meters:.2f} м"

        self.setStyleSheet(f"""
            QFrame#SensorBlock {{
                background-color: #04142A;
                border: 1px solid {color};
                border-radius: 7px;
            }}
        """)

        self.code_label.setStyleSheet(
            f"color: {color}; font-size: 13px; font-weight: bold;"
            "background: transparent; border: none;"
        )
        
        self.value_label.setText(text)
        self.value_label.setStyleSheet(
            f"color: {color}; font-size: 22px; font-weight: bold;"
            "background: transparent; border: none;"
        )
