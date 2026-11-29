from PySide6.QtCore import Signal, QTimer
from PySide6.QtGui import QAction
from PySide6.QtWidgets import (
    QComboBox,
    QStyle,
    QToolBar,
)

from structs.res import AppRes


class ETFToolBar(QToolBar):
    notifyIdxName = Signal(str)

    def __init__(self, res: AppRes):
        super().__init__()
        self.res = res

        self.combo = combo = QComboBox()
        combo.currentTextChanged.connect(self.on_play)
        combo.addItems(res.get_list_etf())
        self.addWidget(combo)

        QTimer.singleShot(100, self.on_play)

    def on_play(self):
        self.notifyIdxName.emit(self.combo.currentText())
