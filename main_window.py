from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
    QButtonGroup, QStackedWidget, QLabel, QMenu
)
from theme import DARK_QSS
from mock_data import MOCK_VIDEOS
from pages.home import HomePage
from pages.explore import ExplorePage
from pages.publish import PublishPage
from pages.my_list import MyListPage
from pages.account import AccountPage
from pages.settings import SettingsPage
from widgets.toast import Toast


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("DARPUB")
        self.resize(1280, 800)
        self.setStyleSheet(DARK_QSS)

        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        # ----- Barre de navigation -----
        nav = QWidget()
        nav.setObjectName("navbar")
        nav.setFixedHeight(60)
        nav_layout = QHBoxLayout(nav)
        nav_layout.setContentsMargins(24, 0, 24, 0)
        nav_layout.setSpacing(8)

        logo = QLabel("DARPUB")
        logo.setObjectName("logo")
        nav_layout.addWidget(logo)
        nav_layout.addSpacing(32)

        self.nav_buttons = []
        self.btn_group = QButtonGroup(self)
        self.btn_group.setExclusive(True)
        tabs = [
            ("Accueil", 0),
            ("Explorer", 1),
            ("Ma Liste", 2),
            ("Publier", 3),
            ("Téléchargements", 4),
        ]
        for label, idx in tabs:
            b = QPushButton(label)
            b.setObjectName("navbtn")
            b.setCheckable(True)
            b.setCursor(Qt.PointingHandCursor)
            b.clicked.connect(lambda _, i=idx: self.switch_tab(i))
            nav_layout.addWidget(b)
            self.btn_group.addButton(b, idx)
            self.nav_buttons.append(b)

        nav_layout.addStretch(1)

        search_btn = QPushButton("Rechercher")
        search_btn.setCursor(Qt.PointingHandCursor)
        search_btn.clicked.connect(lambda: self.switch_tab(1))
        nav_layout.addWidget(search_btn)

        # Avatar cliquable avec menu déroulant
        self.avatar_btn = QPushButton("👤")
        self.avatar_btn.setCursor(Qt.PointingHandCursor)
        self.avatar_btn.setFixedSize(40, 40)
        self.avatar_btn.setStyleSheet("""
            QPushButton {
                background: #2F2F2F;
                border-radius: 20px;
                font-size: 18px;
                padding: 0;
            }
            QPushButton:hover { background: #3F3F3F; }
        """)
        self.avatar_btn.clicked.connect(self._show_avatar_menu)
        nav_layout.addWidget(self.avatar_btn)

        layout.addWidget(nav)

        # ----- Stack de pages -----
        self.stack = QStackedWidget()
        layout.addWidget(self.stack, 1)

        self.stack.addWidget(HomePage(MOCK_VIDEOS, on_play=self.on_play, on_info=self.on_info))
        self.stack.addWidget(ExplorePage(MOCK_VIDEOS, on_play=self.on_play))
        self.stack.addWidget(MyListPage(MOCK_VIDEOS, on_play=self.on_play))
        self.stack.addWidget(PublishPage())
        self.stack.addWidget(self._empty("Téléchargements", "Aucun téléchargement pour l'instant."))
        # Index 5 et 6 : accessibles uniquement via le menu avatar
        self.stack.addWidget(AccountPage(on_logout=self._on_logout))
        self.stack.addWidget(SettingsPage())

        self.nav_buttons[0].setChecked(True)

    def _empty(self, title, message):
        w = QWidget()
        l = QVBoxLayout(w)
        l.setAlignment(Qt.AlignCenter)
        t = QLabel(title)
        t.setStyleSheet("color: #FFFFFF; font-size: 28px; font-weight: 700;")
        t.setAlignment(Qt.AlignCenter)
        l.addWidget(t)
        m = QLabel(message)
        m.setStyleSheet("color: #B3B3B3; font-size: 14px;")
        m.setAlignment(Qt.AlignCenter)
        l.addWidget(m)
        return w

    def _show_avatar_menu(self):
        menu = QMenu(self)
        menu.setStyleSheet("""
            QMenu {
                background-color: #2F2F2F;
                color: #FFFFFF;
                border: 1px solid #4A4A4A;
                border-radius: 6px;
                padding: 6px;
            }
            QMenu::item {
                padding: 8px 24px;
                border-radius: 4px;
            }
            QMenu::item:selected { background-color: #E50914; }
        """)

        menu.addAction("👤  Mon Compte", lambda: self._open_hidden_tab(5))
        menu.addAction("⚙  Paramètres", lambda: self._open_hidden_tab(6))
        menu.addSeparator()
        menu.addAction("❓  Aide", lambda: Toast("Aide (Phase 6)", self))
        menu.addAction("ℹ  À propos", lambda: Toast("DARPUB v1.0.0 — Studio DARpot", self))
        menu.addSeparator()
        menu.addAction("🚪  Quitter", self.close)

        menu.exec(self.avatar_btn.mapToGlobal(self.avatar_btn.rect().bottomLeft()))

    def _open_hidden_tab(self, idx):
        self.stack.setCurrentIndex(idx)
        # Décocher tous les onglets de la barre de nav
        self.btn_group.setExclusive(False)
        for b in self.nav_buttons:
            b.setChecked(False)
        self.btn_group.setExclusive(True)

    def switch_tab(self, idx):
        self.stack.setCurrentIndex(idx)
        self.nav_buttons[idx].setChecked(True)

    def on_play(self, video):
        Toast(f"▶  Lecture de « {video['title']} » (Phase 1)", self)

    def on_info(self, video):
        Toast(f"ⓘ  Détails de « {video['title']} » (Phase 2)", self)

    def _on_logout(self):
        self.stack.setCurrentIndex(0)
        self.nav_buttons[0].setChecked(True)
        Toast("Vous êtes déconnecté (démo)", self)
