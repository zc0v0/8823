import tkinter as tk
from tkinter import messagebox
from config import DIFFICULTY_CONFIG, CELL_SIZE, WINDOW_PADDING
from timer import GameTimer

class MinesweeperGUI:
    def __init__(self, root, game):
        self.root = root
        self.game = game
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
        if hasattr(self, 'board_frame'):
            self.board_frame.destroy()
        
        self.board_frame = tk.Frame(self.root, relief=tk.SUNKEN, bd=3)
        self.board_frame.pack(padx=WINDOW_PADDING, pady=WINDOW_PADDING)
        
        self.buttons = []
        for row in range(self.game.rows):
            row_buttons = []
            for col in range(self.game.cols):
                btn = tk.Button(
                    self.board_frame,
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
        width = self.game.cols * (CELL_SIZE // 2) + WINDOW_PADDING * 2
        height = self.game.rows * (CELL_SIZE // 2) + 100 + WINDOW_PADDING * 2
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
            messagebox.showinfo("游戏结束", "很遗憾，你踩到地雷了！")
        elif self.game.is_game_won():
            self.timer.stop()
            messagebox.showinfo("恭喜获胜", f"恭喜你完成了游戏！用时：{self.timer.get_elapsed_time()}秒")
    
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
