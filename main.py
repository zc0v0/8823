import tkinter as tk
from gui import MinesweeperGUI
from game_logic import MinesweeperGame
from config import DEFAULT_DIFFICULTY

def main():
    root = tk.Tk()
    root.title("扫雷游戏")
    root.resizable(False, False)
    
    game = MinesweeperGame(difficulty=DEFAULT_DIFFICULTY)
    gui = MinesweeperGUI(root, game)
    
    root.mainloop()

if __name__ == "__main__":
    main()
