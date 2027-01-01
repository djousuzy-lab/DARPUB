from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap, QPainter, QLinearGradient, QColor
from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout, QHBoxLayout, QPushButton


class HeroBanner(QWidget):
    def __init__(self, video, on_play=None, on_info=None):
        super().__init__()
        self.setFixedHeight(500)
        self.video = video

        self.bg = QLabel(self)
        self.bg.setGeometry(0, 0, 1280, 500)
        self.bg.setPixmap(self._make_background(1280, 500, video["color1"]))
        self.bg.setScaledContents(True)

        overlay = QWidget(self)
        overlay.setStyleSheet("background: transparent;")
        overlay.setGeometry(48, 0, 800, 500)

        olayout = QVBoxLayout(overlay)
        olayout.setAlignment(Qt.AlignBottom | Qt.AlignLeft)
        olayout.setContentsMargins(0, 0, 0, 60)
        olayout.setSpacing(12)

        title = QLabel(video["title"])
        title.setObjectName("hero_title")
        olayout.addWidget(title)

        desc = QLabel(video["description"])
        desc.setObjectName("hero_desc")
        desc.setWordWrap(True)
        desc.setMaximumWidth(600)
        olayout.addWidget(desc)

        btn_row = QHBoxLayout()
        btn_row.setSpacing(12)

        play_btn = QPushButton("▶  Lecture")
        play_btn.setObjectName("primary")
        play_btn.setMinimumWidth(140)
        if on_play:
            play_btn.clicked.connect(lambda: on_play(video))
        btn_row.addWidget(play_btn)

        info_btn = QPushButton("ⓘ  Plus d'infos")
        info_btn.setMinimumWidth(160)
        if on_info:
            info_btn.clicked.connect(lambda: on_info(video))
        btn_row.addWidget(info_btn)
        btn_row.addStretch(1)

        olayout.addLayout(btn_row)

    def _make_background(self, w, h, c1):
        pix = QPixmap(w, h)
        painter = QPainter(pix)
        grad = QLinearGradient(0, 0, 0, h)
        grad.setColorAt(0, QColor(c1))
        grad.setColorAt(0.7, QColor(c1))
        grad.setColorAt(1, QColor("#141414"))
        painter.fillRect(0, 0, w, h, grad)
        painter.end()
        return pix