import sys

from PySide6.QtWidgets import QApplication
from modules.etfviewer import ETFViewer


def main():
    # QApplication は sys.argv を処理するので、そのまま引数を渡すのが一般的。
    app = QApplication(sys.argv)

    win = ETFViewer()
    win.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
