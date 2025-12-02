# view/leftbar/modes_icon_menu_view.py

from PySide6.QtWidgets import QWidget, QVBoxLayout, QPushButton

from view.style_view import SIDEBAR_BUTTON_STYLE


def create_sidebar_button(text: str) -> QPushButton:
    """Buat tombol kecil untuk sidebar kiri."""
    btn = QPushButton(text)
    btn.setFixedSize(24, 24)
    btn.setStyleSheet(SIDEBAR_BUTTON_STYLE)
    return btn


class LeftModesBar(QWidget):
    """
    Sidebar ikon kecil di kiri.
    Expose:
        self.btn_camera  -> dipakai controller untuk toggle Camera Orientation.
    """

    def __init__(self, parent=None):
        super().__init__(parent)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(5, 10, 5, 10)
        layout.setSpacing(10)

        # ikon utama – yang penting ada ikon kamera
        self.btn_camera = create_sidebar_button("📷")
        self.btn_camera.setCheckable(True)  # bisa punya state aktif

        btn_grid = create_sidebar_button("▦")
        btn_file = create_sidebar_button("📁")
        btn_sync = create_sidebar_button("🔁")
        btn_info = create_sidebar_button("ⓘ")

        layout.addWidget(self.btn_camera)
        layout.addWidget(btn_grid)
        layout.addWidget(btn_file)
        layout.addWidget(btn_sync)
        layout.addStretch()
        layout.addWidget(btn_info)

        self.setFixedWidth(30)
