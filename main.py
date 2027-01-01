import os
import sys
import traceback

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def _run_test():
    """Mode --test : vérifie que tous les modules s'importent ET que les pages s'instancient."""
    result_file = os.path.join(os.path.dirname(os.path.abspath(sys.executable)), "test_result.txt")
    log = []
    try:
        # 1. Import de tous les modules
        import splash
        log.append("STEP 1 OK — splash importé")
        import theme
        log.append("STEP 2 OK — theme importé")
        import mock_data
        log.append("STEP 3 OK — mock_data importé")
        import config
        log.append("STEP 4 OK — config importé")
        from pages import home, explore, publish, my_list, account, settings
        log.append("STEP 5 OK — pages importées")
        from widgets import video_card, carousel, hero_banner, toast
        log.append("STEP 6 OK — widgets importés")
        from main_window import MainWindow
        log.append("STEP 7 OK — main_window importé")

        # 2. Créer QApplication (test que les plugins Qt sont inclus)
        from PySide6.QtWidgets import QApplication
        app = QApplication.instance() or QApplication(sys.argv)
        log.append("STEP 8 OK — QApplication créée")

        # 3. Instancier chaque page (test que chaque page peut se construire)
        videos = mock_data.MOCK_VIDEOS
        _ = home.HomePage(videos, on_play=None, on_info=None)
        log.append("STEP 9 OK — HomePage instanciée")
        _ = explore.ExplorePage(videos, on_play=None)
        log.append("STEP 10 OK — ExplorePage instanciée")
        _ = publish.PublishPage()
        log.append("STEP 11 OK — PublishPage instanciée")
        _ = my_list.MyListPage(videos, on_play=None)
        log.append("STEP 12 OK — MyListPage instanciée")
        _ = account.AccountPage(on_logout=None)
        log.append("STEP 13 OK — AccountPage instanciée")
        _ = settings.SettingsPage()
        log.append("STEP 14 OK — SettingsPage instanciée")

        # 4. Instancier la fenêtre principale complète
        _ = MainWindow()
        log.append("STEP 15 OK — MainWindow instanciée")

        with open(result_file, "w", encoding="utf-8") as f:
            f.write("TEST OK\n")
            f.write("\n".join(log) + "\n")
        sys.exit(0)

    except Exception as e:
        with open(result_file, "w", encoding="utf-8") as f:
            f.write("TEST FAIL\n")
            if log:
                f.write("\n".join(log) + "\n")
            f.write(f"\nERROR: {type(e).__name__}: {e}\n")
            f.write("\n--- TRACEBACK ---\n")
            f.write(traceback.format_exc())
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
