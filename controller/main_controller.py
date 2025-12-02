# controller/main_controller.py

import sys
from PySide6.QtWidgets import QApplication

from view.main_windows import MainWindow
from controller.leftbar.camera_controller import toggle_camera_panel   # << tambah ini


class MainController:
    """Controller utama: inisialisasi app dan koneksi sinyal/slot."""

    def __init__(self):
        self.app = QApplication(sys.argv)
        self.window = MainWindow()

        # === koneksi event UI ===
        self.window.btn_camera.clicked.connect(self.on_camera_icon_clicked)

    # ------- slot / handler -------

    def on_camera_icon_clicked(self):
        # panggil fungsi di model/camera_orientation_controller
        toggle_camera_panel(self.window)

    def run(self):
        self.window.show()
        sys.exit(self.app.exec())
