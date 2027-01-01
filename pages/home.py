from PySide6.QtCore import Qt
from PySide6.QtWidgets import QWidget, QVBoxLayout, QScrollArea
from widgets.hero_banner import HeroBanner
from widgets.carousel import Carousel


class HomePage(QWidget):
    def __init__(self, videos, on_play=None, on_info=None):
        super().__init__()
        self.videos = videos
        self.on_play = on_play
        self.on_info = on_info
        self._build()

    def _build(self):
        main = QVBoxLayout(self)
        main.setContentsMargins(0, 0, 0, 0)
        main.setSpacing(0)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("QScrollArea { background: #141414; border: none; }")

        content = QWidget()
        content.setStyleSheet("background: #141414;")
        layout = QVBoxLayout(content)
        layout.setContentsMargins(0, 0, 0, 32)
        layout.setSpacing(24)

        if self.videos:
            hero = HeroBanner(self.videos[0], on_play=self.on_play, on_info=self.on_info)
            layout.addWidget(hero)

        top10 = sorted(self.videos, key=lambda v: v["views"], reverse=True)[:10]
        layout.addWidget(Carousel("Top 10 aujourd'hui", top10, self.on_play))

        tendances = sorted(self.videos, key=lambda v: v["likes"], reverse=True)[:10]
        layout.addWidget(Carousel("Tendances actuelles", tendances, self.on_play))

        recents = sorted(self.videos, key=lambda v: v["created_at"], reverse=True)[:10]
        layout.addWidget(Carousel("Ajoutés récemment", recents, self.on_play))

        for genre, label in [
            ("action", "Films d'action"),
            ("animation", "Animes & Animation"),
            ("comedie", "Comédies"),
            ("documentaire", "Documentaires"),
            ("thriller", "Thrillers"),
            ("sf", "Science-Fiction"),
        ]:
            filtered = [v for v in self.videos if v["genre_principal"] == genre]
            if filtered:
                layout.addWidget(Carousel(label, filtered, self.on_play))

        scroll.setWidget(content)
        main.addWidget(scroll)