# controller/main_controller.py

import sys
from PySide6.QtWidgets import QApplication

from view.main_moil import MainWindow


class MainController:
    """Controller utama: inisialisasi app dan koneksi sinyal/slot."""

    def __init__(self):
        self.app = QApplication(sys.argv)
        self.window = MainWindow()

        # Di sini nanti kamu bisa connect signal/slot, contoh:
        # self.window.some_button.clicked.connect(self.on_some_button_clicked)

    def run(self):
        self.window.show()
        sys.exit(self.app.exec())


if __name__ == "__main__":
    controller = MainController()
    controller.run()
