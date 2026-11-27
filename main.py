from cli.main_menu import MainMenuPage
from services.tracker import Tracker
from utils.console import countdown_back2main,enter_clear_console

def show_main_menu_page():
    main_menu_page = MainMenuPage()

    while True:
        try:
            chosen_menu = main_menu_page.menu_input()
            main_menu_page.clear_page()
            return chosen_menu
        except ValueError:
            main_menu_page.clear_page()
            print("Please input number 1-7 only!")
            countdown_back2main(5)
            main_menu_page.clear_page()

tracker = Tracker()

while True:
    chosen_menu = show_main_menu_page()

    match chosen_menu:
        case 1:
            tracker.add_subject()
            enter_clear_console()
        case 2:
            tracker.show_subjects()
            enter_clear_console()
        case 3:
            tracker.remove_subject()
            enter_clear_console()
        case 4:
            tracker.add_study_session()
            enter_clear_console()
        case 5:
            tracker.edit_study_session()
            enter_clear_console()
        case 6:
            tracker.show_study_history()
        case 7:
            tracker.exit()
