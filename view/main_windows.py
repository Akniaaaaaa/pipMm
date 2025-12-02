# view/main_moil.py

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QGridLayout,
    QLabel,
    QFrame,
    QSizePolicy,
)

from view.style_view import (
    MAIN_WINDOW_STYLE,
    VIDEO_LABEL_STYLE,
)

# import view sidebar kiri & kanan
from view.leftbar.modes_icon_menu_view import LeftModesBar
from view.leftbar.camera_orientation_view import CameraOrientationPanel
from view.rightbar.modes_icon_menu_view import RightMainBar


def create_video_tile(title: str) -> QFrame:
    """Placeholder panel video; nanti bisa diganti widget video asli."""
    frame = QFrame()
    frame.setFrameShape(QFrame.StyledPanel)
    frame.setObjectName("videoTile")

    label = QLabel(title)
    label.setAlignment(Qt.AlignCenter)
    label.setStyleSheet(VIDEO_LABEL_STYLE)

    layout = QVBoxLayout(frame)
    layout.setContentsMargins(0, 0, 0, 0)
    layout.addWidget(label)

    size_policy = QSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
    frame.setSizePolicy(size_policy)

    return frame


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Moil Meet Layout Demo - PySide6 (MVC)")
        self.resize(1440, 768)

        # Apply style global
        self.setStyleSheet(MAIN_WINDOW_STYLE)

        # atribut yang akan diakses controller
        self.btn_camera = None
        self.camera_panel = None
        self.btn_cam_upside = None
        self.btn_cam_front = None
        self.btn_cam_down = None

        central = QWidget()
        central_layout = QHBoxLayout(central)
        central_layout.setContentsMargins(10, 10, 10, 10)
        central_layout.setSpacing(10)

        # ==== 1) LEFTBAR: icon menu kiri ====
        left_bar = LeftModesBar()
        self.btn_camera = left_bar.btn_camera    # expose ke controller
        central_layout.addWidget(left_bar)

        # ==== 2) LEFTBAR: panel Camera Orientation (awal: hidden) ====
        self.camera_panel = CameraOrientationPanel()
        self.btn_cam_upside = self.camera_panel.btn_cam_upside
        self.btn_cam_front = self.camera_panel.btn_cam_front
        self.btn_cam_down = self.camera_panel.btn_cam_down

        self.camera_panel.setVisible(False)
        central_layout.addWidget(self.camera_panel)

        # ==== 3) Area video utama ====
        central_container = QWidget()
        central_container.setObjectName("centralContainer")
        central_container_layout = QVBoxLayout(central_container)
        central_container_layout.setContentsMargins(40, 40, 40, 40)
        central_container_layout.setSpacing(0)

        video_frame = QFrame()
        video_frame.setObjectName("videoArea")
        video_layout = QGridLayout(video_frame)
        video_layout.setContentsMargins(10, 10, 10, 10)
        video_layout.setHorizontalSpacing(5)
        video_layout.setVerticalSpacing(5)

        # Top big video (span 3 columns)
        top_video = create_video_tile("Main Camera")
        video_layout.addWidget(top_video, 0, 0, 1, 3)

        # Bottom 3 small videos
        bottom_left = create_video_tile("Cam 1")
        bottom_middle = create_video_tile("Cam 2")
        bottom_right = create_video_tile("Cam 3")

        video_layout.addWidget(bottom_left, 1, 0)
        video_layout.addWidget(bottom_middle, 1, 1)
        video_layout.addWidget(bottom_right, 1, 2)

        central_container_layout.addWidget(video_frame)
        central_layout.addWidget(central_container, stretch=1)

        # ==== 4) RIGHTBAR: icon menu kanan ====
        right_bar = RightMainBar()
        central_layout.addWidget(right_bar)

        self.setCentralWidget(central)
