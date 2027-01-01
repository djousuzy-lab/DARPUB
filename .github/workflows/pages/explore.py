from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLineEdit, QComboBox,
    QScrollArea, QGridLayout, QLabel
)
from widgets.video_card import VideoCard


class ExplorePage(QWidget):
    def __init__(self, videos, on_play=None):
        super().__init__()
        self.videos = videos
        self.on_play = on_play
        self._build()

    def _build(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(32, 24, 32, 24)
        layout.setSpacing(16)

        title = QLabel("Explorer")
        title.setStyleSheet("color: #FFFFFF; font-size: 22px; font-weight: 700;")
        layout.addWidget(title)

        self.search = QLineEdit()
        self.search.setPlaceholderText("Rechercher un titre, un genre...")
        self.search.textChanged.connect(self._filter)
        layout.addWidget(self.search)

        frow = QHBoxLayout()
        frow.setSpacing(10)

        self.type_filter = QComboBox()
        self.type_filter.addItems(["Tous les types", "Film", "Série", "Anime", "Documentaire", "Clip", "Podcast"])
        self.type_filter.currentTextChanged.connect(self._filter)
        frow.addWidget(self.type_filter)

        self.genre_filter = QComboBox()
        self.genre_filter.addItems(["Tous les genres", "Action", "Comédie", "Drame", "Horreur", "SF", "Romance", "Animation", "Aventure", "Thriller", "Documentaire"])
        self.genre_filter.currentTextChanged.connect(self._filter)
        frow.addWidget(self.genre_filter)

        self.langue_filter = QComboBox()
        self.langue_filter.addItems(["Toutes les langues", "Français", "Anglais"])
        self.langue_filter.currentTextChanged.connect(self._filter)
        frow.addWidget(self.langue_filter)

        frow.addStretch(1)
        layout.addLayout(frow)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("QScrollArea { background: #141414; border: none; }")

        self.grid_container = QWidget()
        self.grid_container.setStyleSheet("background: #141414;")
        self.grid = QGridLayout(self.grid_container)
        self.grid.setSpacing(16)
        self.grid.setContentsMargins(0, 0, 0, 0)
        self.grid.setAlignment(Qt.AlignTop | Qt.AlignLeft)

        scroll.setWidget(self.grid_container)
        layout.addWidget(scroll, 1)

        self._populate()

    def _populate(self):
        while self.grid.count():
            item = self.grid.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

        q = self.search.text().lower()
        t = self.type_filter.currentText().lower()
        g = self.genre_filter.currentText().lower()
        lg = self.langue_filter.currentText().lower()

        filtered = []
        for v in self.videos:
            if q and q not in v["title"].lower() and q not in v["description"].lower():
                continue
            if t != "tous les types" and v["type"].lower() != t:
                continue
            if g != "tous les genres" and v["genre_principal"].lower() != g:
                continue
            if lg == "français" and v["langue"] != "fr":
                continue
            if lg == "anglais" and v["langue"] != "en":
                continue
            filtered.append(v)

        if not filtered:
            lbl = QLabel("Aucun résultat")
            lbl.setStyleSheet("color: #B3B3B3; font-size: 14px; padding: 40px;")
            self.grid.addWidget(lbl, 0, 0)
            return

        for i, v in enumerate(filtered):
            self.grid.addWidget(VideoCard(v, on_click=self.on_play), i // 4, i % 4)

    def _filter(self):
        self._populate()