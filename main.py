import tkinter as tk
from main_menu import MainMenu
from gui import MinesweeperGUI
from game_logic import MinesweeperGame

class MinesweeperApp:
    def __init__(self, root):
        self.root = root
        self.current_screen = None
        self.game_instance = None
        self.gui_instance = None
        
        self._show_main_menu()
    
    def _clear_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()
        self.current_screen = None
        self.game_instance = None
        self.gui_instance = None
    
    def _show_main_menu(self):
        self._clear_screen()
        self.current_screen = 'menu'
        MainMenu(self.root, self._start_game)
    
    def _start_game(self, difficulty):
        self._clear_screen()
        self.current_screen = 'game'
        self.game_instance = MinesweeperGame(difficulty=difficulty)
        self.gui_instance = MinesweeperGUI(
            self.root, 
            self.game_instance, 
            return_to_menu_callback=self._show_main_menu
        )

def main():
    root = tk.Tk()
    app = MinesweeperApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
