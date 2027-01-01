from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QTextEdit,
    QComboBox, QPushButton, QFormLayout, QCheckBox, QScrollArea, QFrame
)
from widgets.toast import Toast


class PublishPage(QWidget):
    def __init__(self):
        super().__init__()
        self._build()

    def _build(self):
        outer = QVBoxLayout(self)
        outer.setContentsMargins(0, 0, 0, 0)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("QScrollArea { background: #141414; border: none; }")

        content = QWidget()
        content.setStyleSheet("background: #141414;")
        layout = QVBoxLayout(content)
        layout.setContentsMargins(40, 24, 40, 32)
        layout.setSpacing(20)

        title = QLabel("Publier une vidéo")
        title.setStyleSheet("color: #FFFFFF; font-size: 22px; font-weight: 700;")
        layout.addWidget(title)

        note = QLabel("Phase 0 — Le formulaire complet sera branché en Phase 3.")
        note.setStyleSheet("color: #B3B3B3; font-style: italic;")
        layout.addWidget(note)

        # Section 1 — Fichier
        sec1 = self._section("1. Fichier vidéo")
        drop = QFrame()
        drop.setStyleSheet("""
            QFrame {
                background-color: #2F2F2F;
                border: 2px dashed #4A4A4A;
                border-radius: 8px;
                min-height: 120px;
            }
        """)
        dl = QVBoxLayout(drop)
        dl.setAlignment(Qt.AlignCenter)
        dlbl = QLabel("Glissez-déposez votre fichier ici\nou cliquez pour parcourir")
        dlbl.setAlignment(Qt.AlignCenter)
        dlbl.setStyleSheet("color: #B3B3B3; font-size: 14px; border: none;")
        dl.addWidget(dlbl)
        sec1.layout().addWidget(drop)

        # Section 2 — Infos principales
        sec2 = self._section("2. Informations principales")
        form = QFormLayout()
        form.setSpacing(12)

        self.title_edit = QLineEdit()
        self.title_edit.setPlaceholderText("Titre de la vidéo (max 100 car.)")
        form.addRow("Titre *", self.title_edit)

        self.desc_edit = QTextEdit()
        self.desc_edit.setPlaceholderText("Description (optionnel, max 1000 car.)")
        self.desc_edit.setFixedHeight(80)
        form.addRow("Description", self.desc_edit)

        self.type_combo = QComboBox()
        self.type_combo.addItems(["Film", "Série", "Anime", "Documentaire", "Clip", "Podcast", "Autre"])
        form.addRow("Type *", self.type_combo)

        self.genre_combo = QComboBox()
        self.genre_combo.addItems(["Action", "Comédie", "Drame", "Horreur", "SF", "Romance", "Animation", "Aventure", "Thriller", "Documentaire"])
        form.addRow("Genre principal *", self.genre_combo)

        sec2.layout().addLayout(form)

        # Section 3 — Classification
        sec3 = self._section("3. Classification")
        form3 = QFormLayout()
        form3.setSpacing(12)

        self.langue_combo = QComboBox()
        self.langue_combo.addItems(["Français", "Anglais", "Espagnol", "Arabe", "Autre"])
        form3.addRow("Langue *", self.langue_combo)

        self.badge_combo = QComboBox()
        self.badge_combo.addItems(["Tous publics", "7+", "12+", "16+", "18+"])
        form3.addRow("Badge d'âge *", self.badge_combo)

        self.annee_edit = QLineEdit()
        self.annee_edit.setPlaceholderText("2024")
        form3.addRow("Année de sortie", self.annee_edit)

        self.pays_combo = QComboBox()
        self.pays_combo.addItems(["France", "Cameroun", "USA", "Nigeria", "Belgique", "Autre"])
        form3.addRow("Pays d'origine", self.pays_combo)

        sec3.layout().addLayout(form3)

        # Section 4 — Confirmations
        sec4 = self._section("4. Confirmations")
        self.chk_rights = QCheckBox("J'affirme détenir les droits sur cette vidéo ou qu'elle est libre de droits")
        sec4.layout().addWidget(self.chk_rights)
        self.chk_rules = QCheckBox("Je respecte les règles de la communauté DARPUB")
        sec4.layout().addWidget(self.chk_rules)

        # Buttons
        brow = QHBoxLayout()
        brow.addStretch(1)
        cancel = QPushButton("Annuler")
        brow.addWidget(cancel)
        publish_btn = QPushButton("Publier")
        publish_btn.setObjectName("accent")
        publish_btn.setMinimumWidth(140)
        publish_btn.clicked.connect(self._on_publish)
        brow.addWidget(publish_btn)
        layout.addLayout(brow)

        scroll.setWidget(content)
        outer.addWidget(scroll)

    def _section(self, title):
        frame = QFrame()
        frame.setStyleSheet("""
            QFrame {
                background-color: #1F1F1F;
                border-radius: 8px;
                border: 1px solid #2F2F2F;
            }
        """)
        l = QVBoxLayout(frame)
        l.setContentsMargins(20, 16, 20, 16)
        l.setSpacing(12)
        lbl = QLabel(title)
        lbl.setStyleSheet("color: #FFFFFF; font-size: 15px; font-weight: 600; border: none;")
        l.addWidget(lbl)
        return frame

    def _on_publish(self):
        Toast("Phase 0 — la publication sera branchée en Phase 3", self)