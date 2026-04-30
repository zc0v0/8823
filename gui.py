import tkinter as tk
from tkinter import messagebox
from config import DIFFICULTY_CONFIG
from timer import GameTimer

class MinesweeperGUI:
    def __init__(self, root, game, return_to_menu_callback=None):
        self.root = root
        self.game = game
        self.timer = GameTimer()
        self.buttons = []
        self.current_difficulty = game.difficulty
        self.return_to_menu_callback = return_to_menu_callback
        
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
        
        self.root.title("扫雷游戏")
        self.root.resizable(False, False)
        
        self._create_menu()
        self._create_header()
        self._create_board()
        self._update_status()
        
        self.root.update_idletasks()
        self._center_window()
    
    def _create_menu(self):
        menubar = tk.Menu(self.root)
        game_menu = tk.Menu(menubar, tearoff=0)
        game_menu.add_command(label="新游戏 (F2)", accelerator="F2", command=self._new_game)
        game_menu.add_separator()
        
        difficulty_menu = tk.Menu(game_menu, tearoff=0)
        self.difficulty_var = tk.StringVar(value=self.current_difficulty)
        
        for key, config in DIFFICULTY_CONFIG.items():
            difficulty_menu.add_radiobutton(
                label=config['name'],
                variable=self.difficulty_var,
                value=key,
                command=lambda k=key: self._change_difficulty(k)
            )
        
        game_menu.add_cascade(label="难度选择", menu=difficulty_menu)
        game_menu.add_separator()
        
        if self.return_to_menu_callback:
            game_menu.add_command(label="返回主菜单", command=self._return_to_menu)
            game_menu.add_separator()
        
        game_menu.add_command(label="退出", command=self.root.quit)
        
        menubar.add_cascade(label="游戏", menu=game_menu)
        self.root.config(menu=menubar)
        
        self.root.bind('<F2>', lambda e: self._new_game())
        self.root.bind('<Escape>', lambda e: self._return_to_menu() if self.return_to_menu_callback else None)
    
    def _create_header(self):
        self.header_frame = tk.Frame(self.root, bg='#C0C0C0', relief=tk.SUNKEN, bd=3)
        self.header_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.mine_frame = tk.Frame(self.header_frame, bg='#000000', relief=tk.SUNKEN, bd=2)
        self.mine_frame.pack(side=tk.LEFT, padx=10, pady=10)
        self.mine_count_label = tk.Label(
            self.mine_frame,
            text="010",
            font=("Digital-7", 24, "bold"),
            fg='#FF0000',
            bg='#000000',
            width=3
        )
        self.mine_count_label.pack()
        
        self.restart_btn = tk.Button(
            self.header_frame,
            text="😊",
            font=("Arial", 16),
            width=3,
            relief=tk.RAISED,
            bd=3,
            command=self._new_game
        )
        self.restart_btn.pack(side=tk.LEFT, padx=20, pady=10)
        
        self.menu_btn = tk.Button(
            self.header_frame,
            text="🏠",
            font=("Arial", 16),
            width=3,
            relief=tk.RAISED,
            bd=3,
            command=self._return_to_menu
        )
        self.menu_btn.pack(side=tk.LEFT, padx=5, pady=10)
        
        self.timer_frame = tk.Frame(self.header_frame, bg='#000000', relief=tk.SUNKEN, bd=2)
        self.timer_frame.pack(side=tk.RIGHT, padx=10, pady=10)
        self.timer_label = tk.Label(
            self.timer_frame,
            text="000",
            font=("Digital-7", 24, "bold"),
            fg='#FF0000',
            bg='#000000',
            width=3
        )
        self.timer_label.pack()
    
    def _create_board(self):
        if hasattr(self, 'board_frame'):
            self.board_frame.destroy()
        
        self.board_frame = tk.Frame(self.root, bg='#C0C0C0', relief=tk.SUNKEN, bd=3)
        self.board_frame.pack(padx=10, pady=(0, 10))
        
        self.buttons = []
        for row in range(self.game.rows):
            row_buttons = []
            for col in range(self.game.cols):
                btn = tk.Button(
                    self.board_frame,
                    text="",
                    width=2,
                    height=1,
                    font=("Arial", 12, "bold"),
                    relief=tk.RAISED,
                    bd=3,
                    bg='#C0C0C0',
                    activebackground='#C0C0C0'
                )
                btn.grid(row=row, column=col, padx=1, pady=1)
                btn.bind("<Button-1>", lambda e, r=row, c=col: self._left_click(r, c))
                btn.bind("<Button-3>", lambda e, r=row, c=col: self._right_click(r, c))
                btn.bind("<Button-2>", lambda e, r=row, c=col: self._middle_click(r, c))
                row_buttons.append(btn)
            self.buttons.append(row_buttons)
        
        self._update_board()
    
    def _center_window(self):
        window_width = self.root.winfo_width()
        window_height = self.root.winfo_height()
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = int((screen_width - window_width) / 2)
        y = int((screen_height - window_height) / 2)
        self.root.geometry(f'+{x}+{y}')
    
    def _update_board(self):
        for row in range(self.game.rows):
            for col in range(self.game.cols):
                state = self.game.get_cell_state(row, col)
                btn = self.buttons[row][col]
                
                if state == 'hidden':
                    btn.config(
                        text="",
                        bg='#C0C0C0',
                        relief=tk.RAISED,
                        fg='#000000'
                    )
                elif state == 'flagged':
                    btn.config(
                        text="🚩",
                        bg='#C0C0C0',
                        relief=tk.RAISED,
                        fg='#000000'
                    )
                elif state == 'mine':
                    btn.config(
                        text="💣",
                        bg='#FF0000',
                        relief=tk.SUNKEN,
                        fg='#000000'
                    )
                else:
                    num = int(state)
                    if num == 0:
                        btn.config(
                            text="",
                            bg='#E0E0E0',
                            relief=tk.SUNKEN
                        )
                    else:
                        btn.config(
                            text=str(num),
                            fg=self.number_colors[num],
                            bg='#E0E0E0',
                            relief=tk.SUNKEN
                        )
    
    def _update_status(self):
        mine_count = self.game.get_mine_count()
        mine_text = f"{mine_count:03d}" if mine_count >= 0 else f"{abs(mine_count):03d}"
        if mine_count < 0:
            mine_text = '-' + mine_text[1:]
        self.mine_count_label.config(text=mine_text)
        
        elapsed = self.timer.get_elapsed_time()
        self.timer_label.config(text=f"{elapsed:03d}")
        
        if self.game.is_game_won():
            self.restart_btn.config(text="😎")
        elif self.game.is_game_over():
            self.restart_btn.config(text="😵")
        else:
            self.restart_btn.config(text="😊")
    
    def _left_click(self, row, col):
        if self.game.is_game_over() or self.game.is_game_won():
            return
        
        if not self.timer.is_running():
            self.timer.start()
            self._start_timer_update()
        
        self.restart_btn.config(text="🤔")
        self.game.click_cell(row, col)
        self._update_board()
        self._update_status()
        
        if self.game.is_game_over():
            self.timer.stop()
            self._reveal_incorrect_flags()
            self._show_game_over_dialog(won=False)
        elif self.game.is_game_won():
            self.timer.stop()
            self._flag_all_remaining()
            self._show_game_over_dialog(won=True)
    
    def _right_click(self, row, col):
        if self.game.is_game_over() or self.game.is_game_won():
            return
        
        self.game.toggle_flag(row, col)
        self._update_board()
        self._update_status()
    
    def _middle_click(self, row, col):
        if self.game.is_game_over() or self.game.is_game_won():
            return
        
        state = self.game.get_cell_state(row, col)
        if state in ['hidden', 'flagged']:
            return
        
        num = int(state)
        if num == 0:
            return
        
        flagged_count = 0
        neighbors = []
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if dr == 0 and dc == 0:
                    continue
                new_row, new_col = row + dr, col + dc
                if 0 <= new_row < self.game.rows and 0 <= new_col < self.game.cols:
                    neighbors.append((new_row, new_col))
                    if self.game.flagged[new_row][new_col]:
                        flagged_count += 1
        
        if flagged_count == num:
            if not self.timer.is_running():
                self.timer.start()
                self._start_timer_update()
            
            for neighbor_row, neighbor_col in neighbors:
                if not self.game.flagged[neighbor_row][neighbor_col]:
                    self.game.click_cell(neighbor_row, neighbor_col)
            
            self._update_board()
            self._update_status()
            
            if self.game.is_game_over():
                self.timer.stop()
                self._reveal_incorrect_flags()
                self._show_game_over_dialog(won=False)
            elif self.game.is_game_won():
                self.timer.stop()
                self._flag_all_remaining()
                self._show_game_over_dialog(won=True)
    
    def _reveal_incorrect_flags(self):
        for row in range(self.game.rows):
            for col in range(self.game.cols):
                if self.game.flagged[row][col] and self.game.grid[row][col] != -1:
                    btn = self.buttons[row][col]
                    btn.config(text="❌", bg='#FFCCCC', relief=tk.SUNKEN)
    
    def _flag_all_remaining(self):
        for row in range(self.game.rows):
            for col in range(self.game.cols):
                if not self.game.revealed[row][col] and not self.game.flagged[row][col]:
                    if self.game.grid[row][col] == -1:
                        self.game.flagged[row][col] = True
        self.game.mine_count = 0
        self._update_board()
        self._update_status()
    
    def _show_game_over_dialog(self, won):
        if won:
            title = "🎉 恭喜获胜！"
            message = f"恭喜你完成了游戏！\n用时：{self.timer.get_elapsed_time()} 秒\n\n你想做什么？"
        else:
            title = "💥 游戏结束"
            message = f"很遗憾，你踩到地雷了！\n用时：{self.timer.get_elapsed_time()} 秒\n\n你想做什么？"
        
        dialog = tk.Toplevel(self.root)
        dialog.title(title)
        dialog.resizable(False, False)
        dialog.transient(self.root)
        dialog.grab_set()
        
        label = tk.Label(dialog, text=message, font=("Arial", 12), padx=20, pady=20)
        label.pack()
        
        btn_frame = tk.Frame(dialog)
        btn_frame.pack(pady=10)
        
        new_game_btn = tk.Button(
            btn_frame,
            text="🔄 再来一局",
            font=("Arial", 11, "bold"),
            width=12,
            command=lambda: [dialog.destroy(), self._new_game()]
        )
        new_game_btn.pack(side=tk.LEFT, padx=10)
        
        if self.return_to_menu_callback:
            menu_btn = tk.Button(
                btn_frame,
                text="🏠 返回主菜单",
                font=("Arial", 11, "bold"),
                width=12,
                command=lambda: [dialog.destroy(), self._return_to_menu()]
            )
            menu_btn.pack(side=tk.LEFT, padx=10)
        
        quit_btn = tk.Button(
            btn_frame,
            text="🚪 退出游戏",
            font=("Arial", 11, "bold"),
            width=12,
            command=lambda: [dialog.destroy(), self.root.quit()]
        )
        quit_btn.pack(side=tk.LEFT, padx=10)
        
        dialog.update_idletasks()
        x = self.root.winfo_x() + (self.root.winfo_width() - dialog.winfo_width()) // 2
        y = self.root.winfo_y() + (self.root.winfo_height() - dialog.winfo_height()) // 2
        dialog.geometry(f'+{x}+{y}')
    
    def _start_timer_update(self):
        if self.timer.is_running():
            self._update_status()
            self.root.after(1000, self._start_timer_update)
    
    def _new_game(self):
        self.timer.reset()
        self.game.restart(self.current_difficulty)
        self._create_board()
        self._update_status()
        self.root.update_idletasks()
        self._center_window()
    
    def _change_difficulty(self, difficulty):
        if difficulty != self.current_difficulty:
            self.current_difficulty = difficulty
            self.timer.reset()
            self.game.restart(difficulty)
            self._create_board()
            self._update_status()
            self.root.update_idletasks()
            self._center_window()
    
    def _return_to_menu(self):
        if self.return_to_menu_callback:
            self.timer.stop()
            self.root.unbind('<F2>')
            self.root.unbind('<Escape>')
            self.return_to_menu_callback()
