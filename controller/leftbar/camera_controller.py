# model/camera_orientation_controller.py

from PySide6.QtWidgets import QMainWindow


def toggle_camera_panel(main_window: QMainWindow) -> None:
    """
    Show / hide panel Camera Orientation.

    main_window: instance dari view.MainWindow yang punya atribut camera_panel
    """
    panel = getattr(main_window, "camera_panel", None)
    if panel is None:
        return  # aman kalau belum dibuat

    panel.setVisible(not panel.isVisible())
