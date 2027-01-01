DARK_QSS = """
QMainWindow, QWidget {
    background-color: #141414;
    color: #FFFFFF;
    font-family: 'Segoe UI';
    font-size: 13px;
}
#navbar {
    background-color: #141414;
    border-bottom: 1px solid #2F2F2F;
}
#logo {
    color: #E50914;
    font-size: 22px;
    font-weight: 900;
    letter-spacing: 1px;
}
#navbtn {
    background: transparent;
    border: none;
    color: #B3B3B3;
    padding: 8px 16px;
    font-size: 14px;
    font-weight: 600;
}
#navbtn:hover { color: #FFFFFF; }
#navbtn:checked {
    color: #FFFFFF;
    border-bottom: 3px solid #E50914;
}
QLineEdit, QTextEdit, QComboBox {
    background-color: #2F2F2F;
    border: 1px solid #2F2F2F;
    border-radius: 4px;
    padding: 8px 12px;
    color: #FFFFFF;
}
QLineEdit:focus, QTextEdit:focus, QComboBox:focus { border: 1px solid #E50914; }
QComboBox QAbstractItemView {
    background-color: #2F2F2F;
    color: #FFFFFF;
    selection-background-color: #E50914;
}
QPushButton {
    background-color: #2F2F2F;
    color: #FFFFFF;
    border: none;
    border-radius: 4px;
    padding: 10px 20px;
    font-size: 14px;
    font-weight: 600;
}
QPushButton:hover { background-color: #3F3F3F; }
#primary {
    background-color: #FFFFFF;
    color: #000000;
    font-weight: 700;
}
#primary:hover { background-color: #E5E5E5; }
#accent {
    background-color: #E50914;
    color: #FFFFFF;
    font-weight: 700;
}
#accent:hover { background-color: #F6121D; }
#section_title {
    color: #FFFFFF;
    font-size: 22px;
    font-weight: 700;
    padding-left: 32px;
}
#hero_title {
    color: #FFFFFF;
    font-size: 42px;
    font-weight: 700;
}
#hero_desc { color: #B3B3B3; font-size: 14px; }
#card_title {
    color: #FFFFFF;
    font-size: 13px;
    font-weight: 600;
}
#card_meta { color: #B3B3B3; font-size: 11px; }
QScrollArea { background-color: transparent; border: none; }
QScrollBar:horizontal {
    background: #141414; height: 8px;
}
QScrollBar::handle:horizontal {
    background: #2F2F2F; border-radius: 4px; min-width: 40px;
}
QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {
    background: none; width: 0px;
}
QScrollBar:vertical {
    background: #141414; width: 8px;
}
QScrollBar::handle:vertical {
    background: #2F2F2F; border-radius: 4px;
}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    background: none; height: 0px;
}
QFormLayout { background: transparent; }
QLabel { background: transparent; }
"""
