from PySide6.QtCore import Qt
from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QScrollArea, QHBoxLayout
from .video_card import VideoCard


class Carousel(QWidget):
    def __init__(self, title, videos, on_click=None):
        super().__init__()
        self.videos = videos
        self.on_click = on_click

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(8)

        lbl = QLabel(title)
        lbl.setObjectName("section_title")
        layout.addWidget(lbl)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        scroll.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        scroll.setFixedHeight(220)
        scroll.setStyleSheet("QScrollArea { background: transparent; border: none; }")

        container = QWidget()
        container.setStyleSheet("background: transparent;")
        hlayout = QHBoxLayout(container)
        hlayout.setContentsMargins(32, 0, 32, 0)
        hlayout.setSpacing(10)

        for v in videos:
            hlayout.addWidget(VideoCard(v, on_click=on_click))

        hlayout.addStretch(1)
        scroll.setWidget(container)

        def wheelEvent(e):
            scroll.horizontalScrollBar().setValue(
                scroll.horizontalScrollBar().value() - e.angleDelta().y()
            )
        container.wheelEvent = wheelEvent

        layout.addWidget(scroll)