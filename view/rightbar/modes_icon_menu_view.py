# view/rightbar/main_icon_menu_view.py

from PySide6.QtWidgets import QWidget, QVBoxLayout, QPushButton

from view.style_view import SIDEBAR_BUTTON_STYLE


def create_sidebar_button(text: str) -> QPushButton:
    """Buat tombol kecil untuk sidebar kanan."""
    btn = QPushButton(text)
    btn.setFixedSize(24, 24)
    btn.setStyleSheet(SIDEBAR_BUTTON_STYLE)
    return btn


class RightMainBar(QWidget):
    """
    Sidebar ikon kecil di kanan (settings, user, dll).
    """

    def __init__(self, parent=None):
        super().__init__(parent)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(5, 10, 5, 10)
        layout.setSpacing(10)

        btn_settings = create_sidebar_button("⚙")
        btn_user = create_sidebar_button("👤")
        btn_full = create_sidebar_button("🗖")
        btn_lock = create_sidebar_button("🔒")

        layout.addWidget(btn_settings)
        layout.addWidget(btn_user)
        layout.addWidget(btn_full)
        layout.addWidget(btn_lock)
        layout.addStretch()

        self.setFixedWidth(30)
