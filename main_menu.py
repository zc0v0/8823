import tkinter as tk
from tkinter import font
from config import DIFFICULTY_CONFIG

class MainMenu:
    def __init__(self, root, start_game_callback):
        self.root = root
        self.start_game_callback = start_game_callback
        self.selected_difficulty = None
        
        self._create_menu()
    
    def _create_menu(self):
        self.root.title("扫雷游戏 - 主菜单")
        self.root.resizable(False, False)
        
        self.menu_frame = tk.Frame(self.root, padx=50, pady=30)
        self.menu_frame.pack(fill=tk.BOTH, expand=True)
        
        title_font = font.Font(family="Arial", size=24, weight="bold")
        title_label = tk.Label(
            self.menu_frame,
            text="💣 经典扫雷游戏 💣",
            font=title_font,
            pady=20
        )
        title_label.pack()
        
        instruction_font = font.Font(family="Arial", size=12)
        instruction_label = tk.Label(
            self.menu_frame,
            text="请选择难度级别开始游戏：",
            font=instruction_font,
            pady=10
        )
        instruction_label.pack()
        
        self.difficulty_var = tk.StringVar(value="easy")
        
        for key, config in DIFFICULTY_CONFIG.items():
            btn_frame = tk.Frame(self.menu_frame, pady=10)
            btn_frame.pack(fill=tk.X)
            
            btn = tk.Radiobutton(
                btn_frame,
                text=config['name'],
                variable=self.difficulty_var,
                value=key,
                font=("Arial", 14),
                indicatoron=0,
                width=20,
                height=2,
                relief=tk.RAISED,
                bd=3,
                command=lambda k=key: self._select_difficulty(k)
            )
            btn.pack(expand=True)
        
        start_btn = tk.Button(
            self.menu_frame,
            text="开始游戏",
            font=("Arial", 16, "bold"),
            width=15,
            height=2,
            bg="#4CAF50",
            fg="white",
            relief=tk.RAISED,
            bd=3,
            command=self._start_game
        )
        start_btn.pack(pady=20)
        
        quit_btn = tk.Button(
            self.menu_frame,
            text="退出游戏",
            font=("Arial", 12),
            width=10,
            height=1,
            bg="#f44336",
            fg="white",
            relief=tk.RAISED,
            bd=2,
            command=self.root.quit
        )
        quit_btn.pack(pady=10)
        
        self._center_window()
    
    def _select_difficulty(self, difficulty):
        self.selected_difficulty = difficulty
    
    def _start_game(self):
        difficulty = self.difficulty_var.get()
        self.menu_frame.destroy()
        self.start_game_callback(self.root, difficulty)
    
    def _center_window(self):
        window_width = 400
        window_height = 500
        
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        
        x = (screen_width - window_width) // 2
        y = (screen_height - window_height) // 2
        
        self.root.geometry(f"{window_width}x{window_height}+{x}+{y}")
    
    def show(self):
        self.menu_frame.pack(fill=tk.BOTH, expand=True)
        self.root.title("扫雷游戏 - 主菜单")
        self._center_window()
