import tkinter as tk
from tkinter import messagebox
from config import DIFFICULTY_CONFIG, CELL_SIZE, WINDOW_PADDING
from timer import GameTimer

class MinesweeperGUI:
    def __init__(self, root, game, return_to_menu_callback=None):
        self.root = root
        self.game = game
        self.return_to_menu_callback = return_to_menu_callback
        self.timer = GameTimer()
        self.buttons = []
        
        self.number_colors = {
            0: '#000000',
            1: '#0000FF',
            2: '#008000',
            3: '#FF0000',
            4: '#000080',
            5: '#800000',
            6: '#008080',
            7: '#000000',
            8: '#808080'
        }
        
        self._create_menu()
        self._create_status_bar()
        self._create_board()
        self._update_status_bar()
        self.root.resizable(True, True)
        self.root.title("扫雷游戏 - 游戏中")
    
    def _create_menu(self):
        menubar = tk.Menu(self.root)
        game_menu = tk.Menu(menubar, tearoff=0)
        game_menu.add_command(label="新游戏", command=self._new_game)
        game_menu.add_separator()
        
        difficulty_menu = tk.Menu(game_menu, tearoff=0)
        for key, config in DIFFICULTY_CONFIG.items():
            difficulty_menu.add_command(
                label=config['name'],
                command=lambda k=key: self._change_difficulty(k)
            )
        
        game_menu.add_cascade(label="难度选择", menu=difficulty_menu)
        game_menu.add_separator()
        
        if self.return_to_menu_callback:
            game_menu.add_command(label="返回主菜单", command=self._return_to_main_menu)
            game_menu.add_separator()
        
        game_menu.add_command(label="退出", command=self.root.quit)
        
        menubar.add_cascade(label="游戏", menu=game_menu)
        self.root.config(menu=menubar)
    
    def _create_status_bar(self):
        self.status_frame = tk.Frame(self.root, relief=tk.SUNKEN, bd=1)
        self.status_frame.pack(fill=tk.X, pady=(WINDOW_PADDING//2, 0))
        
        self.mine_count_label = tk.Label(
            self.status_frame,
            text="💣 剩余: 10",
            font=("Arial", 12, "bold"),
            width=12,
            relief=tk.SUNKEN,
            bd=1
        )
        self.mine_count_label.pack(side=tk.LEFT, padx=10, pady=5)
        
        self.difficulty_label = tk.Label(
            self.status_frame,
            text="🎯 难度: 初级",
            font=("Arial", 12, "bold"),
            width=12,
            relief=tk.SUNKEN,
            bd=1
        )
        self.difficulty_label.pack(side=tk.LEFT, padx=10, pady=5)
        
        self.timer_label = tk.Label(
            self.status_frame,
            text="⏱️ 时间: 000",
            font=("Arial", 12, "bold"),
            width=12,
            relief=tk.SUNKEN,
            bd=1
        )
        self.timer_label.pack(side=tk.RIGHT, padx=10, pady=5)
        
        self.status_label = tk.Label(
            self.status_frame,
            text="😊 准备开始",
            font=("Arial", 12, "bold"),
            width=12,
            relief=tk.SUNKEN,
            bd=1
        )
        self.status_label.pack(side=tk.LEFT, padx=10, pady=5)
    
    def _create_board(self):
        if hasattr(self, 'board_container'):
            self.board_container.destroy()
        
        self.board_container = tk.Frame(self.root)
        self.board_container.pack(padx=WINDOW_PADDING, pady=WINDOW_PADDING, fill=tk.BOTH, expand=True)
        
        self.canvas = tk.Canvas(self.board_container)
        self.scrollbar_y = tk.Scrollbar(self.board_container, orient=tk.VERTICAL, command=self.canvas.yview)
        self.scrollbar_x = tk.Scrollbar(self.board_container, orient=tk.HORIZONTAL, command=self.canvas.xview)
        
        self.scrollable_frame = tk.Frame(self.canvas)
        
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )
        
        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar_y.set, xscrollcommand=self.scrollbar_x.set)
        
        self.scrollbar_y.pack(side=tk.RIGHT, fill=tk.Y)
        self.scrollbar_x.pack(side=tk.BOTTOM, fill=tk.X)
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        self.buttons = []
        for row in range(self.game.rows):
            row_buttons = []
            for col in range(self.game.cols):
                btn = tk.Button(
                    self.scrollable_frame,
                    width=2,
                    height=1,
                    font=("Arial", 10, "bold"),
                    relief=tk.RAISED,
                    bd=2
                )
                btn.grid(row=row, column=col, padx=1, pady=1)
                btn.bind("<Button-1>", lambda e, r=row, c=col: self._left_click(r, c))
                btn.bind("<Button-3>", lambda e, r=row, c=col: self._right_click(r, c))
                row_buttons.append(btn)
            self.buttons.append(row_buttons)
        
        self._update_board()
        self._update_window_size()
    
    def _update_window_size(self):
        btn_width = 30
        btn_height = 30
        
        board_width = self.game.cols * btn_width + 40
        board_height = self.game.rows * btn_height + 150
        
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        
        max_width = int(screen_width * 0.9)
        max_height = int(screen_height * 0.9)
        
        width = min(board_width, max_width)
        height = min(board_height, max_height)
        
        self.root.geometry(f"{width}x{height}")
    
    def _update_board(self):
        for row in range(self.game.rows):
            for col in range(self.game.cols):
                state = self.game.get_cell_state(row, col)
                btn = self.buttons[row][col]
                
                if state == 'hidden':
                    btn.config(text="", bg="#C0C0C0", relief=tk.RAISED)
                elif state == 'flagged':
                    btn.config(text="🚩", bg="#C0C0C0", relief=tk.RAISED)
                elif state == 'mine':
                    btn.config(text="💣", bg="#FF0000", relief=tk.SUNKEN)
                else:
                    num = int(state)
                    if num == 0:
                        btn.config(text="", bg="#E0E0E0", relief=tk.SUNKEN)
                    else:
                        btn.config(
                            text=str(num),
                            fg=self.number_colors[num],
                            bg="#E0E0E0",
                            relief=tk.SUNKEN
                        )
    
    def _update_status_bar(self):
        self.mine_count_label.config(text=f"💣 剩余: {self.game.get_mine_count():03d}")
        
        difficulty_name = DIFFICULTY_CONFIG[self.game.difficulty]['name']
        self.difficulty_label.config(text=f"🎯 {difficulty_name}")
        
        elapsed = self.timer.get_elapsed_time()
        self.timer_label.config(text=f"⏱️ 时间: {elapsed:03d}")
        
        if self.game.is_game_won():
            self.status_label.config(text="😎 胜利!")
        elif self.game.is_game_over():
            self.status_label.config(text="😵 游戏结束")
        elif self.timer.is_running():
            self.status_label.config(text="🤔 进行中...")
        else:
            self.status_label.config(text="😊 准备开始")
    
    def _left_click(self, row, col):
        if self.game.is_game_over() or self.game.is_game_won():
            return
        
        if not self.timer.is_running():
            self.timer.start()
            self._start_timer_update()
        
        self.game.click_cell(row, col)
        self._update_board()
        self._update_status_bar()
        
        if self.game.is_game_over():
            self.timer.stop()
            self._show_game_over_dialog(False)
        elif self.game.is_game_won():
            self.timer.stop()
            self._show_game_over_dialog(True)
    
    def _show_game_over_dialog(self, is_won):
        dialog = tk.Toplevel(self.root)
        dialog.title("游戏结束")
        dialog.resizable(False, False)
        
        if is_won:
            message = f"🎉 恭喜你获胜！\n\n用时：{self.timer.get_elapsed_time()} 秒"
            bg_color = "#E8F5E9"
        else:
            message = "💣 很遗憾，你踩到地雷了！\n\n游戏结束"
            bg_color = "#FFEBEE"
        
        dialog.configure(bg=bg_color)
        
        label = tk.Label(
            dialog,
            text=message,
            font=("Arial", 14),
            bg=bg_color,
            pady=20,
            padx=30
        )
        label.pack()
        
        button_frame = tk.Frame(dialog, bg=bg_color, pady=15)
        button_frame.pack()
        
        if self.return_to_menu_callback:
            menu_btn = tk.Button(
                button_frame,
                text="返回主菜单",
                font=("Arial", 12),
                width=12,
                bg="#2196F3",
                fg="white",
                command=lambda: self._return_to_main_menu_from_dialog(dialog)
            )
            menu_btn.pack(side=tk.LEFT, padx=10)
        
        new_game_btn = tk.Button(
            button_frame,
            text="再来一局",
            font=("Arial", 12),
            width=12,
            bg="#4CAF50",
            fg="white",
            command=lambda: self._new_game_from_dialog(dialog)
        )
        new_game_btn.pack(side=tk.LEFT, padx=10)
        
        quit_btn = tk.Button(
            button_frame,
            text="退出游戏",
            font=("Arial", 12),
            width=12,
            bg="#f44336",
            fg="white",
            command=self.root.quit
        )
        quit_btn.pack(side=tk.LEFT, padx=10)
        
        dialog.transient(self.root)
        dialog.grab_set()
        
        screen_width = dialog.winfo_screenwidth()
        screen_height = dialog.winfo_screenheight()
        x = (screen_width - 350) // 2
        y = (screen_height - 200) // 2
        dialog.geometry(f"350x200+{x}+{y}")
    
    def _new_game_from_dialog(self, dialog):
        dialog.destroy()
        self._new_game()
    
    def _return_to_main_menu_from_dialog(self, dialog):
        dialog.destroy()
        self._return_to_main_menu()
    
    def _return_to_main_menu(self):
        if self.return_to_menu_callback:
            self.timer.reset()
            self.return_to_menu_callback(self.root)
    
    def _right_click(self, row, col):
        if self.game.is_game_over() or self.game.is_game_won():
            return
        
        self.game.toggle_flag(row, col)
        self._update_board()
        self._update_status_bar()
    
    def _start_timer_update(self):
        if self.timer.is_running():
            self._update_status_bar()
            self.root.after(1000, self._start_timer_update)
    
    def _new_game(self):
        self.timer.reset()
        self.game.restart()
        self._create_board()
        self._update_status_bar()
    
    def _change_difficulty(self, difficulty):
        self.timer.reset()
        self.game.restart(difficulty)
        self._create_board()
        self._update_status_bar()
