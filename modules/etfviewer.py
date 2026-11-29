import os

from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QMainWindow
from matplotlib.backends.backend_qtagg import (
    NavigationToolbar2QT as NavigationToolbar,
)

from modules.charts import CandleStickCharts
from modules.toolbar import ETFToolBar
from structs.res import AppRes


class ETFViewer(QMainWindow):
    __app_name__ = "ETFViewer"
    __version__ = "0.1.0"
    __author__ = "Fuhito Suguri"
    __license__ = "MIT"

    def __init__(self):
        super().__init__()
        self.res = res = AppRes()

        # ウィンドウアイコンとタイトルを設定
        self.setWindowIcon(
            QIcon(os.path.join(self.res.dir_image, "etf.png"))
        )
        title_win = f"{self.__app_name__} - {self.__version__}"
        self.setWindowTitle(title_win)

        # ツール・バー
        toolbar = ETFToolBar(res)
        toolbar.notifyIdxName.connect(self.on_play)
        self.addToolBar(toolbar)

        # チャート
        self.charts = charts = CandleStickCharts(res)
        self.setCentralWidget(self.charts)

        # チャート用ツールバー（下部）
        self.addToolBar(
            Qt.ToolBarArea.BottomToolBarArea,
            NavigationToolbar(charts)
        )

    def on_play(self, name_idx: str):
        self.charts.plot(name_idx)
