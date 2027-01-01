from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QScrollArea, QGridLayout,
    QComboBox, QPushButton
)
from widgets.video_card import VideoCard


class MyListPage(QWidget):
    def __init__(self, videos, on_play=None):
        super().__init__()
        self.all_videos = videos
        self.on_play = on_play
        self.saved_ids = {v["id"] for v in videos[:5]}  # démo : 5 vidéos dans Ma Liste
        self._build()

    def _build(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(32, 24, 32, 24)
        layout.setSpacing(16)

        header = QHBoxLayout()
        title = QLabel("Ma Liste")
        title.setStyleSheet("color: #FFFFFF; font-size: 22px; font-weight: 700;")
        header.addWidget(title)

        count = QLabel(f"{len(self.saved_ids)} vidéo(s) sauvegardée(s)")
        count.setStyleSheet("color: #B3B3B3; font-size: 13px; padding-left: 12px;")
        header.addWidget(count)
        header.addStretch(1)

        self.sort_combo = QComboBox()
        self.sort_combo.addItems(["Ajoutés récemment", "Titre A→Z", "Durée", "Plus vus"])
        self.sort_combo.currentTextChanged.connect(self._populate)
        header.addWidget(self.sort_combo)
        layout.addLayout(header)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("QScrollArea { background: #141414; border: none; }")

        self.container = QWidget()
        self.container.setStyleSheet("background: #141414;")
        self.grid = QGridLayout(self.container)
        self.grid.setSpacing(16)
        self.grid.setContentsMargins(0, 0, 0, 0)
        self.grid.setAlignment(Qt.AlignTop | Qt.AlignLeft)

        scroll.setWidget(self.container)
        layout.addWidget(scroll, 1)

        self._populate()

    def _populate(self):
        while self.grid.count():
            item = self.grid.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

        saved = [v for v in self.all_videos if v["id"] in self.saved_ids]
        sort = self.sort_combo.currentText()
        if sort == "Titre A→Z":
            saved = sorted(saved, key=lambda v: v["title"])
        elif sort == "Durée":
            saved = sorted(saved, key=lambda v: v["duree_secondes"], reverse=True)
        elif sort == "Plus vus":
            saved = sorted(saved, key=lambda v: v["views"], reverse=True)
        else:
            saved = sorted(saved, key=lambda v: v["created_at"], reverse=True)

        if not saved:
            empty = QLabel("Votre liste est vide.\nAjoutez des vidéos avec le bouton + sur une carte.")
            empty.setAlignment(Qt.AlignCenter)
            empty.setStyleSheet("color: #B3B3B3; font-size: 14px; padding: 80px;")
            self.grid.addWidget(empty, 0, 0)
            return

        for i, v in enumerate(saved):
            self.grid.addWidget(VideoCard(v, on_click=self.on_play), i // 4, i % 4)
