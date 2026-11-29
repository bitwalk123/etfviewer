from PySide6.QtCore import Signal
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
        combo.addItems(res.get_list_etf())
        self.addWidget(combo)

        action_play = QAction("Play", self)
        icon_play = self.style().standardIcon(
            QStyle.StandardPixmap.SP_MediaPlay
        )
        action_play.setIcon(icon_play)
        action_play.triggered.connect(self.on_play)
        self.addAction(action_play)

    def on_play(self):
        self.notifyIdxName.emit(self.combo.currentText())
