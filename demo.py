from PyQt6.QtWidgets import QApplication

from common import STYLE
from lab1 import build


if __name__ == "__main__":
    app = QApplication([])
    app.setStyleSheet(STYLE)
    window = build()
    window.setWindowTitle("Лабораторная № 1 · Вариант 12")
    window.resize(720, 440)
    window.show()
    raise SystemExit(app.exec())
