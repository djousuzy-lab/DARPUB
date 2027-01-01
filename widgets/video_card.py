from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap, QPainter, QLinearGradient, QColor, QFont
from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel


class VideoCard(QWidget):
    def __init__(self, video, on_click=None, width=250, height=140):
        super().__init__()
        self.video = video
        self.on_click = on_click
        self.setFixedSize(width, height + 52)
        self.setCursor(Qt.PointingHandCursor)
        self.setObjectName("card")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(4)

        self.image = QLabel()
        self.image.setFixedSize(width, height)
        self.image.setStyleSheet("border-radius: 6px;")
        self.image.setPixmap(self._make_placeholder(video["title"], width, height, video["color1"], video["color2"]))
        self.image.setScaledContents(True)
        layout.addWidget(self.image)

        title = QLabel(video["title"])
        title.setObjectName("card_title")
        title.setMaximumWidth(width)
        layout.addWidget(title)

        meta = QLabel(f"{video.get('created_at', '')} · {video.get('qualite', '')}")
        meta.setObjectName("card_meta")
        layout.addWidget(meta)

        self.setStyleSheet("VideoCard { border-radius: 6px; background: transparent; } VideoCard:hover { background-color: #181818; }")

    def _make_placeholder(self, title, w, h, c1, c2):
        pix = QPixmap(w, h)
        painter = QPainter(pix)
        grad = QLinearGradient(0, 0, w, h)
        grad.setColorAt(0, QColor(c1))
        grad.setColorAt(1, QColor(c2))
        painter.fillRect(0, 0, w, h, grad)
        painter.setPen(QColor("#FFFFFF"))
        painter.setFont(QFont("Segoe UI", 10, QFont.Bold))
        painter.drawText(pix.rect(), Qt.AlignCenter | Qt.TextWordWrap, title[:30])
        painter.end()
        return pix

    def mousePressEvent(self, e):
        if self.on_click:
            self.on_click(self.video)