from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QScrollArea, QFrame,
    QFormLayout, QLineEdit, QPushButton, QComboBox, QCheckBox, QSpinBox,
    QRadioButton, QButtonGroup, QFileDialog
)
from widgets.toast import Toast


class SettingsPage(QWidget):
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

        title = QLabel("Paramètres")
        title.setStyleSheet("color: #FFFFFF; font-size: 22px; font-weight: 700;")
        layout.addWidget(title)

        # 1. Stockage et fichiers
        s1 = self._section("Stockage et fichiers")
        f1 = QFormLayout()
        f1.setSpacing(12)

        dir_row = QHBoxLayout()
        self.dir_edit = QLineEdit(r"C:\Users\Toi\Documents\DARPUB\Downloads")
        dir_row.addWidget(self.dir_edit, 1)
        browse_btn = QPushButton("Parcourir…")
        browse_btn.clicked.connect(self._browse)
        dir_row.addWidget(browse_btn)
        f1.addRow("Dossier de téléchargement", dir_row)

        self.existing_combo = QComboBox()
        self.existing_combo.addItems(["Renommer automatiquement", "Remplacer", "Ignorer"])
        f1.addRow("Fichier existant", self.existing_combo)

        self.chk_date = QCheckBox("Créer des sous-dossiers par date")
        f1.addRow("", self.chk_date)

        self.chk_open = QCheckBox("Ouvrir le dossier à la fin d'un téléchargement")
        self.chk_open.setChecked(True)
        f1.addRow("", self.chk_open)

        s1.layout().addLayout(f1)

        # 2. Qualité et format
        s2 = self._section("Qualité et format par défaut")
        f2 = QFormLayout()
        f2.setSpacing(12)

        self.quality_combo = QComboBox()
        self.quality_combo.addItems(["Meilleure disponible", "1080p", "720p", "480p", "Audio uniquement"])
        f2.addRow("Résolution préférée", self.quality_combo)

        self.format_combo = QComboBox()
        self.format_combo.addItems(["MP4", "MKV", "WEBM", "MP3"])
        f2.addRow("Format de sortie", self.format_combo)

        self.chk_thumb = QCheckBox("Télécharger la miniature")
        self.chk_thumb.setChecked(True)
        f2.addRow("", self.chk_thumb)

        self.chk_subs = QCheckBox("Inclure les sous-titres si disponibles")
        f2.addRow("", self.chk_subs)

        s2.layout().addLayout(f2)

        # 3. Lecture
        s3 = self._section("Lecture")
        f3 = QFormLayout()
        f3.setSpacing(12)

        self.mode_combo = QComboBox()
        self.mode_combo.addItems(["Streaming direct", "Télécharger puis lire"])
        f3.addRow("Mode de lecture", self.mode_combo)

        self.subs_default = QComboBox()
        self.subs_default.addItems(["Aucun", "Français", "Anglais"])
        f3.addRow("Sous-titres par défaut", self.subs_default)

        self.chk_autoplay = QCheckBox("Lancer la bande-annonce dans la Hero automatiquement")
        self.chk_autoplay.setChecked(True)
        f3.addRow("", self.chk_autoplay)

        s3.layout().addLayout(f3)

        # 4. Téléchargement et réseau
        s4 = self._section("Téléchargement et réseau")
        f4 = QFormLayout()
        f4.setSpacing(12)

        self.spin_conc = QSpinBox()
        self.spin_conc.setRange(1, 10)
        self.spin_conc.setValue(3)
        f4.addRow("Téléchargements simultanés", self.spin_conc)

        self.chk_resume = QCheckBox("Reprise automatique en cas de coupure")
        self.chk_resume.setChecked(True)
        f4.addRow("", self.chk_resume)

        self.chk_limit = QCheckBox("Limiter la vitesse maximale")
        f4.addRow("", self.chk_limit)

        s4.layout().addLayout(f4)

        # 5. Apparence
        s5 = self._section("Apparence")
        f5 = QFormLayout()
        f5.setSpacing(12)

        theme_row = QHBoxLayout()
        self.rb_dark = QRadioButton("Sombre")
        self.rb_light = QRadioButton("Clair")
        self.rb_dark.setChecked(True)
        theme_row.addWidget(self.rb_dark)
        theme_row.addWidget(self.rb_light)
        theme_row.addStretch(1)
        f5.addRow("Thème", theme_row)

        self.langue_combo = QComboBox()
        self.langue_combo.addItems(["Français", "English", "Español"])
        f5.addRow("Langue", self.langue_combo)

        self.close_combo = QComboBox()
        self.close_combo.addItems(["Réduire dans la barre des tâches", "Quitter complètement"])
        f5.addRow("À la fermeture", self.close_combo)

        s5.layout().addLayout(f5)

        # 6. À propos
        s6 = self._section("À propos")
        about = QLabel("DARPUB — Plateforme de streaming communautaire\nVersion 1.0.0 (Phase 0)\nCréé par le Studio DARpot")
        about.setStyleSheet("color: #B3B3B3; font-size: 13px;")
        s6.layout().addWidget(about)

        update_btn = QPushButton("Vérifier les mises à jour")
        update_btn.clicked.connect(lambda: Toast("Vous êtes à jour", self))
        s6.layout().addWidget(update_btn)

        # Boutons finaux
        brow = QHBoxLayout()
        brow.addStretch(1)
        reset_btn = QPushButton("Réinitialiser les paramètres")
        reset_btn.clicked.connect(lambda: Toast("Paramètres réinitialisés (démo)", self))
        brow.addWidget(reset_btn)
        save_btn = QPushButton("Enregistrer")
        save_btn.setObjectName("accent")
        save_btn.clicked.connect(lambda: Toast("✅ Paramètres enregistrés", self))
        brow.addWidget(save_btn)
        layout.addLayout(brow)

        scroll.setWidget(content)
        outer.addWidget(scroll)

    def _section(self, title):
        frame = QFrame()
        frame.setStyleSheet("QFrame { background: #1F1F1F; border-radius: 8px; border: 1px solid #2F2F2F; }")
        l = QVBoxLayout(frame)
        l.setContentsMargins(20, 16, 20, 16)
        l.setSpacing(12)
        lbl = QLabel(title)
        lbl.setStyleSheet("color: #FFFFFF; font-size: 15px; font-weight: 600; border: none;")
        l.addWidget(lbl)
        return frame

    def _browse(self):
        d = QFileDialog.getExistingDirectory(self, "Choisir le dossier de téléchargement")
        if d:
            self.dir_edit.setText(d)
