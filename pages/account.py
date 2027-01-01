from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QFrame,
    QFormLayout, QLineEdit, QComboBox, QScrollArea, QMessageBox
)
from widgets.toast import Toast


class AccountPage(QWidget):
    def __init__(self, on_logout=None):
        super().__init__()
        self.on_logout = on_logout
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
        layout.setSpacing(24)

        title = QLabel("Mon Compte")
        title.setStyleSheet("color: #FFFFFF; font-size: 22px; font-weight: 700;")
        layout.addWidget(title)

        # ----- Profil -----
        sec1 = self._section("Profil")
        form = QFormLayout()
        form.setSpacing(12)

        self.pseudo = QLineEdit("jean_dupont")
        self.pseudo.setReadOnly(True)
        self.pseudo.setStyleSheet("background: #1F1F1F; color: #B3B3B3;")
        form.addRow("Pseudo", self.pseudo)

        self.prenom = QLineEdit("Jean")
        form.addRow("Prénom", self.prenom)

        self.nom = QLineEdit("Dupont")
        form.addRow("Nom", self.nom)

        self.bio = QLineEdit("Passionné de cinéma")
        form.addRow("Bio", self.bio)

        self.pays = QComboBox()
        self.pays.addItems(["France", "Cameroun", "USA", "Nigeria", "Belgique", "Autre"])
        form.addRow("Pays", self.pays)

        self.email = QLineEdit("jean.dupont@gmail.com")
        self.email.setReadOnly(True)
        self.email.setStyleSheet("background: #1F1F1F; color: #B3B3B3;")
        form.addRow("Email (privé)", self.email)

        sec1.layout().addLayout(form)

        save_row = QHBoxLayout()
        save_row.addStretch(1)
        save_btn = QPushButton("Enregistrer les modifications")
        save_btn.setObjectName("accent")
        save_btn.clicked.connect(lambda: Toast("✅ Profil enregistré (démo)", self))
        save_row.addWidget(save_btn)
        sec1.layout().addLayout(save_row)

        # ----- Statistiques -----
        sec2 = self._section("Mes statistiques")
        stats_row = QHBoxLayout()
        stats_row.setSpacing(16)
        for label, value in [("Vidéos publiées", "3"), ("Vidéos regardées", "27"), ("Téléchargements", "8"), ("Likes donnés", "42")]:
            stat = QFrame()
            stat.setStyleSheet("QFrame { background: #2F2F2F; border-radius: 6px; padding: 16px; }")
            sl = QVBoxLayout(stat)
            v = QLabel(value)
            v.setStyleSheet("color: #E50914; font-size: 28px; font-weight: 700;")
            v.setAlignment(Qt.AlignCenter)
            sl.addWidget(v)
            l = QLabel(label)
            l.setStyleSheet("color: #B3B3B3; font-size: 12px;")
            l.setAlignment(Qt.AlignCenter)
            sl.addWidget(l)
            stats_row.addWidget(stat)
        sec2.layout().addLayout(stats_row)

        # ----- Compte Google -----
        sec3 = self._section("Compte Google lié")
        google_row = QHBoxLayout()
        google_info = QLabel("jean.dupont@gmail.com\nConnecté via Google OAuth")
        google_info.setStyleSheet("color: #B3B3B3; font-size: 13px;")
        google_row.addWidget(google_info, 1)
        unlink_btn = QPushButton("Déconnecter")
        unlink_btn.clicked.connect(self._on_logout)
        google_row.addWidget(unlink_btn)
        sec3.layout().addLayout(google_row)

        # ----- Zone danger -----
        sec4 = self._section("Zone de danger")
        warn = QLabel("La suppression du compte est définitive. Toutes vos vidéos publiées seront retirées de DARPUB.")
        warn.setStyleSheet("color: #B3B3B3; font-size: 13px;")
        warn.setWordWrap(True)
        sec4.layout().addWidget(warn)

        del_btn = QPushButton("Supprimer mon compte")
        del_btn.setStyleSheet("background: #7F1D1D; color: #FFFFFF;")
        del_btn.clicked.connect(self._on_delete)
        sec4.layout().addWidget(del_btn)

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

    def _on_logout(self):
        reply = QMessageBox.question(self, "Déconnexion",
            "Voulez-vous vraiment vous déconnecter ?\nVos téléchargements en cours continueront.",
            QMessageBox.Yes | QMessageBox.No)
        if reply == QMessageBox.Yes:
            if self.on_logout:
                self.on_logout()

    def _on_delete(self):
        reply = QMessageBox.warning(self, "Supprimer le compte",
            "Cette action est IRRÉVERSIBLE.\n\nTapez « SUPPRIMER » pour confirmer (démo).",
            QMessageBox.Cancel | QMessageBox.Ok)
        if reply == QMessageBox.Ok:
            Toast("Suppression de compte (Phase 6)", self)
