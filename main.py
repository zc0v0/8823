import tkinter as tk
from gui import MinesweeperGUI
from game_logic import MinesweeperGame
from main_menu import MainMenu

def start_game(root, difficulty):
    game = MinesweeperGame(difficulty=difficulty)
    gui = MinesweeperGUI(root, game, return_to_main_menu)

def return_to_main_menu(root):
    for widget in root.winfo_children():
        widget.destroy()
    
    MainMenu(root, start_game)

def main():
    root = tk.Tk()
    
    MainMenu(root, start_game)
    
    root.mainloop()

if __name__ == "__main__":
    main()
