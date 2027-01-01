from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import QLabel


class Toast(QLabel):
    def __init__(self, message, parent=None, duration=3000):
        super().__init__(message, parent)
        self.setStyleSheet("""
            background-color: #2F2F2F;
            color: #FFFFFF;
            border: 2px solid #E50914;
            border-radius: 6px;
            padding: 12px 20px;
            font-size: 13px;
            font-weight: 600;
        """)
        self.setAlignment(Qt.AlignCenter)
        self.adjustSize()
        if parent:
            p_rect = parent.rect()
            self.move(p_rect.width() - self.width() - 30, p_rect.height() - self.height() - 30)
        self.show()
        QTimer.singleShot(duration, self.close)