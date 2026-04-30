import tkinter as tk
from tkinter import font
from config import DIFFICULTY_CONFIG

class MainMenu:
    def __init__(self, root, start_game_callback):
        self.root = root
        self.start_game_callback = start_game_callback
        self.selected_difficulty = tk.StringVar(value='easy')
        
        self._setup_window()
        self._create_widgets()
    
    def _setup_window(self):
        self.root.title("扫雷游戏 - 主菜单")
        self.root.resizable(False, False)
        
        window_width = 400
        window_height = 450
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = int((screen_width - window_width) / 2)
        y = int((screen_height - window_height) / 2)
        self.root.geometry(f'{window_width}x{window_height}+{x}+{y}')
    
    def _create_widgets(self):
        title_font = font.Font(family="Arial", size=28, weight="bold")
        subtitle_font = font.Font(family="Arial", size=12)
        button_font = font.Font(family="Arial", size=14, weight="bold")
        
        main_frame = tk.Frame(self.root, bg='#C0C0C0')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        title_label = tk.Label(
            main_frame,
            text="💣 扫雷游戏",
            font=title_font,
            bg='#C0C0C0',
            fg='#000080'
        )
        title_label.pack(pady=(20, 10))
        
        subtitle_label = tk.Label(
            main_frame,
            text="经典扫雷，等你挑战！",
            font=subtitle_font,
            bg='#C0C0C0',
            fg='#666666'
        )
        subtitle_label.pack(pady=(0, 30))
        
        difficulty_frame = tk.Frame(main_frame, bg='#C0C0C0', relief=tk.SUNKEN, bd=2)
        difficulty_frame.pack(fill=tk.X, padx=20, pady=10)
        
        difficulty_title = tk.Label(
            difficulty_frame,
            text="选择难度",
            font=button_font,
            bg='#C0C0C0'
        )
        difficulty_title.pack(pady=10)
        
        for key, config in DIFFICULTY_CONFIG.items():
            rb = tk.Radiobutton(
                difficulty_frame,
                text=config['name'],
                variable=self.selected_difficulty,
                value=key,
                font=("Arial", 11),
                bg='#C0C0C0',
                activebackground='#C0C0C0',
                selectcolor='#E0E0E0',
                indicatoron=0,
                width=25,
                relief=tk.RAISED,
                bd=2,
                padx=10,
                pady=5
            )
            rb.pack(pady=5)
        
        start_btn = tk.Button(
            main_frame,
            text="开始游戏",
            font=button_font,
            width=20,
            height=2,
            bg='#4CAF50',
            fg='white',
            activebackground='#45a049',
            relief=tk.RAISED,
            bd=3,
            command=self._start_game
        )
        start_btn.pack(pady=20)
        
        instructions_frame = tk.Frame(main_frame, bg='#C0C0C0')
        instructions_frame.pack(fill=tk.X, pady=10)
        
        instructions = [
            "🖱️ 左键：翻开格子",
            "🖱️ 右键：插旗标记地雷",
            "🖱️ 中键：自动翻开周围格子（当旗帜足够时）",
            "⌨️ F2：重新开始游戏"
        ]
        
        for instr in instructions:
            label = tk.Label(
                instructions_frame,
                text=instr,
                font=("Arial", 9),
                bg='#C0C0C0',
                fg='#444444',
                anchor='w'
            )
            label.pack(fill=tk.X, padx=10)
    
    def _start_game(self):
        difficulty = self.selected_difficulty.get()
        self.start_game_callback(difficulty)
    
    def show(self):
        self._setup_window()
    
    def hide(self):
        for widget in self.root.winfo_children():
            widget.destroy()
