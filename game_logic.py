import random
from config import DIFFICULTY_CONFIG

class MinesweeperGame:
    def __init__(self, difficulty='easy'):
        self.difficulty = difficulty
        config = DIFFICULTY_CONFIG[difficulty]
        
        self.rows = config['rows']
        self.cols = config['cols']
        self.total_mines = config['mines']
        
        self.grid = [[0 for _ in range(self.cols)] for _ in range(self.rows)]
        self.revealed = [[False for _ in range(self.cols)] for _ in range(self.rows)]
        self.flagged = [[False for _ in range(self.cols)] for _ in range(self.rows)]
        
        self.game_over = False
        self.game_won = False
        self.mine_count = self.total_mines
        self.revealed_count = 0
        
        self._place_mines()
        self._calculate_adjacent_mines()
    
    def _place_mines(self):
        mine_positions = []
        while len(mine_positions) < self.total_mines:
            row = random.randint(0, self.rows - 1)
            col = random.randint(0, self.cols - 1)
            if (row, col) not in mine_positions:
                mine_positions.append((row, col))
                self.grid[row][col] = -1
    
    def _calculate_adjacent_mines(self):
        for row in range(self.rows):
            for col in range(self.cols):
                if self.grid[row][col] == -1:
                    continue
                
                count = 0
                for dr in [-1, 0, 1]:
                    for dc in [-1, 0, 1]:
                        if dr == 0 and dc == 0:
                            continue
                        
                        new_row, new_col = row + dr, col + dc
                        if 0 <= new_row < self.rows and 0 <= new_col < self.cols:
                            if self.grid[new_row][new_col] == -1:
                                count += 1
                
                self.grid[row][col] = count
    
    def _get_neighbors(self, row, col):
        neighbors = []
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if dr == 0 and dc == 0:
                    continue
                
                new_row, new_col = row + dr, col + dc
                if 0 <= new_row < self.rows and 0 <= new_col < self.cols:
                    neighbors.append((new_row, new_col))
        
        return neighbors
    
    def _reveal_empty(self, row, col):
        if self.revealed[row][col] or self.flagged[row][col]:
            return
        
        self.revealed[row][col] = True
        self.revealed_count += 1
        
        if self.grid[row][col] == 0:
            for neighbor_row, neighbor_col in self._get_neighbors(row, col):
                if not self.revealed[neighbor_row][neighbor_col] and not self.flagged[neighbor_row][neighbor_col]:
                    self._reveal_empty(neighbor_row, neighbor_col)
    
    def click_cell(self, row, col):
        if self.game_over or self.game_won or self.revealed[row][col] or self.flagged[row][col]:
            return False
        
        if self.grid[row][col] == -1:
            self.game_over = True
            self._reveal_all_mines()
            return True
        
        self._reveal_empty(row, col)
        self._check_win()
        return True
    
    def toggle_flag(self, row, col):
        if self.game_over or self.game_won or self.revealed[row][col]:
            return False
        
        self.flagged[row][col] = not self.flagged[row][col]
        
        if self.flagged[row][col]:
            self.mine_count -= 1
        else:
            self.mine_count += 1
        
        return True
    
    def _reveal_all_mines(self):
        for row in range(self.rows):
            for col in range(self.cols):
                if self.grid[row][col] == -1:
                    self.revealed[row][col] = True
    
    def _check_win(self):
        total_cells = self.rows * self.cols
        if self.revealed_count == total_cells - self.total_mines:
            self.game_won = True
            return True
        return False
    
    def restart(self, difficulty=None):
        if difficulty:
            self.difficulty = difficulty
        
        config = DIFFICULTY_CONFIG[self.difficulty]
        self.rows = config['rows']
        self.cols = config['cols']
        self.total_mines = config['mines']
        
        self.grid = [[0 for _ in range(self.cols)] for _ in range(self.rows)]
        self.revealed = [[False for _ in range(self.cols)] for _ in range(self.rows)]
        self.flagged = [[False for _ in range(self.cols)] for _ in range(self.rows)]
        
        self.game_over = False
        self.game_won = False
        self.mine_count = self.total_mines
        self.revealed_count = 0
        
        self._place_mines()
        self._calculate_adjacent_mines()
    
    def get_cell_state(self, row, col):
        if self.flagged[row][col]:
            return 'flagged'
        elif self.revealed[row][col]:
            if self.grid[row][col] == -1:
                return 'mine'
            else:
                return str(self.grid[row][col])
        else:
            return 'hidden'
    
    def is_game_over(self):
        return self.game_over
    
    def is_game_won(self):
        return self.game_won
    
    def get_mine_count(self):
        return self.mine_count
