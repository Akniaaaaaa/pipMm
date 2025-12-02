# model/styles.py

MAIN_WINDOW_STYLE = """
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

SIDEBAR_BUTTON_STYLE = """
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

VIDEO_LABEL_STYLE = """
QLabel {
    color: #f5f5f5;
    font-size: 16px;
    font-weight: 500;
}
"""

CAMERA_PANEL_TITLE_STYLE = """
QLabel {
    color: #ffffff;
    font-size: 13px;
    font-weight: 600;
}
"""

CAMERA_OPTION_BUTTON_STYLE = """
QPushButton {
    text-align: left;
    padding: 8px 10px;
    margin: 4px 0;
    border-radius: 6px;
    border: none;
    background-color: transparent;
    color: #e0e0e0;
    font-size: 12px;
}
QPushButton:hover {
    background-color: #4a90e2;
}
QPushButton:checked {
    background-color: #4a90e2;
    color: #ffffff;
}
"""
