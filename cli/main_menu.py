from utils.console import force_clear_console

class MainMenuPage:
    def show_menus(self):
        print("===== STUDY TRACKER =====")
        self.menu_list = ["Add subject",
                     "Show subjects",
                     "Remove subject",
                     "Add study session",
                     "Edit study session",
                     "Show study history",
                     "Exit"]
        for ind,menu in enumerate(self.menu_list):
            print(f"{ind+1}. {menu}")


    def menu_input(self):
        self.show_menus()
        chosen_menu = int(input("Choose a menu: "))
        if chosen_menu not in range(1,len(self.menu_list)+1):
            raise ValueError
        return chosen_menu

    def clear_page(self):
        force_clear_console()
        