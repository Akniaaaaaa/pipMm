import sys
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QGridLayout,
    QPushButton,
    QLabel,
    QFrame,
    QSizePolicy,
)


def create_sidebar_button(text: str) -> QPushButton:
    """Buat tombol kecil vertikal untuk sidebar (ikon bisa diganti nanti)."""
    btn = QPushButton(text)
    btn.setFixedSize(40, 40)
    btn.setStyleSheet(
        """
        QPushButton {
            background-color: #30353b;
            color: #e0e0e0;
            border: none;
            border-radius: 6px;
            font-size: 14px;
        }
        QPushButton:hover {
            background-color: #3e444b;
        }
        QPushButton:pressed {
            background-color: #25292e;
        }
        """
    )
    return btn


def create_video_tile(title: str) -> QFrame:
    """Placeholder panel video (bisa diganti widget video asli)."""
    frame = QFrame()
    frame.setFrameShape(QFrame.StyledPanel)
    frame.setObjectName("videoTile")

    label = QLabel(title)
    label.setAlignment(Qt.AlignCenter)
    label.setStyleSheet(
        """
        QLabel {
            color: #f5f5f5;
            font-size: 16px;
            font-weight: 500;
        }
        """
    )

    layout = QVBoxLayout(frame)
    layout.setContentsMargins(0, 0, 0, 0)
    layout.addWidget(label)

    size_policy = QSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
    frame.setSizePolicy(size_policy)

    return frame


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Moil Meet Layout Demo - PySide6")
        self.resize(1440, 768)

        # Warna background keseluruhan
        self.setStyleSheet(
            """
            QMainWindow {
                background-color: #2b2f33;
            }
            #centralContainer {
                background-color: #1f2226;
                border-radius: 4px;
            }
            #videoArea {
                background-color: #000000;
                border-radius: 4px;
                border: 2px solid #15181c;
            }
            #videoTile {
                background-color: #2a2e33;
                border: 1px solid #15181c;
                border-radius: 2px;
            }
            """
        )

        central = QWidget()
        central_layout = QHBoxLayout(central)
        central_layout.setContentsMargins(10, 10, 10, 10)
        central_layout.setSpacing(10)

        # ===== Left Sidebar =====
        left_sidebar = self.build_sidebar()
        central_layout.addWidget(left_sidebar)

        # ===== Central Video Area =====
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

        # ===== Right Sidebar =====
        right_sidebar = self.build_sidebar(right=True)
        central_layout.addWidget(right_sidebar)

        self.setCentralWidget(central)

    def build_sidebar(self, right: bool = False) -> QWidget:
        """Sidebar kiri/kanan dengan beberapa tombol ikon."""
        sidebar = QWidget()
        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setContentsMargins(5, 20, 5, 20)
        sidebar_layout.setSpacing(10)

        if not right:
            buttons = ["☰", "■", "⟳", "📁", "💾"]
        else:
            buttons = ["⚙", "👤", "📷", "🔇"]

        for text in buttons:
            sidebar_layout.addWidget(create_sidebar_button(text))

        sidebar_layout.addStretch()
        sidebar.setFixedWidth(60)
        return sidebar


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
