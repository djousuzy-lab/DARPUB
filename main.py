import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def _run_test():
    result_file = os.path.join(os.path.dirname(os.path.abspath(sys.executable)), "test_result.txt")
    try:
        import splash
        import theme
        import mock_data
        from pages import home, explore, publish, my_list, account, settings
        from widgets import video_card, carousel, hero_banner, toast
        from main_window import MainWindow
        from PySide6.QtWidgets import QApplication
        with open(result_file, "w", encoding="utf-8") as f:
            f.write("TEST OK — tous les modules DARPUB chargés\n")
        sys.exit(0)
    except Exception as e:
        with open(result_file, "w", encoding="utf-8") as f:
            f.write(f"TEST FAIL — {type(e).__name__}: {e}\n")
        sys.exit(1)


if "--test" in sys.argv:
    _run_test()

from PySide6.QtWidgets import QApplication
from splash import SplashScreen
from main_window import MainWindow


def main():
    app = QApplication(sys.argv)
    app.setApplicationName("DARPUB")

    splash = SplashScreen()
    window = MainWindow()

    def on_splash_done():
        splash.close()
        window.show()

    splash.finished.connect(on_splash_done)
    splash.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
