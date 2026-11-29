from PySide6.QtWidgets import QMainWindow
from modules.toolbar import ETFToolBar

from structs.res import AppRes


class ETFViewer(QMainWindow):
    __app_name__ = "ETFViewer"
    __version__ = "0.0.1"
    __author__ = "Fuhito Suguri"
    __license__ = "MIT"

    def __init__(self):
        super().__init__()
        self.res = res = AppRes()

        # ウィンドウタイトルを設定
        title_win = f"{self.__app_name__} - {self.__version__}"
        self.setWindowTitle(title_win)

        # ツール・バー
        toolbar = ETFToolBar(res)
        toolbar.notifyIdxName.connect(self.on_play)
        self.addToolBar(toolbar)

    def on_play(self, name_idx:str):
        print(name_idx)