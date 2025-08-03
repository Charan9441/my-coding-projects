import tkinter as tk
from tkinter import messagebox
import random

class TicTacToe:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Tic Tac Toe")
        self.root.geometry("400x500")
        self.root.configure(bg='#2c3e50')
        
        # Game state
        self.board = [['' for _ in range(3)] for _ in range(3)]
        self.current_player = 'X'
        self.game_over = False
        
        # UI elements
        self.buttons = []
        self.status_label = None
        
        self.create_ui()
        
    def create_ui(self):
        # Title
        title = tk.Label(
            self.root,
            text="🎮 Tic Tac Toe",
            font=('Arial', 24, 'bold'),
            fg='#ecf0f1',
            bg='#2c3e50'
        )
        title.pack(pady=20)
        
        # Status label
        self.status_label = tk.Label(
            self.root,
            text="Player X's turn",
            font=('Arial', 16),
            fg='#3498db',
            bg='#2c3e50'
        )
        self.status_label.pack(pady=10)
        
        # Game board frame
        board_frame = tk.Frame(self.root, bg='#2c3e50')
        board_frame.pack(pady=20)
        
        # Create 3x3 grid of buttons
        for i in range(3):
            row = []
            for j in range(3):
                button = tk.Button(
                    board_frame,
                    text='',
                    font=('Arial', 20, 'bold'),
                    width=5,
                    height=2,
                    bg='#34495e',
                    fg='white',
                    command=lambda r=i, c=j: self.make_move(r, c),
                    cursor='hand2'
                )
                button.grid(row=i, column=j, padx=2, pady=2)
                row.append(button)
            self.buttons.append(row)
        
        # Control buttons
        control_frame = tk.Frame(self.root, bg='#2c3e50')
        control_frame.pack(pady=20)
        
        new_game_btn = tk.Button(
            control_frame,
            text="New Game",
            font=('Arial', 14, 'bold'),
            bg='#27ae60',
            fg='white',
            command=self.new_game,
            cursor='hand2',
            padx=20
        )
        new_game_btn.pack(side=tk.LEFT, padx=10)
        
        vs_computer_btn = tk.Button(
            control_frame,
            text="vs Computer",
            font=('Arial', 14, 'bold'),
            bg='#e74c3c',
            fg='white',
            command=self.play_vs_computer,
            cursor='hand2',
            padx=20
        )
        vs_computer_btn.pack(side=tk.LEFT, padx=10)
        
        # Instructions
        instructions = tk.Label(
            self.root,
            text="Click on any square to make your move!",
            font=('Arial', 12),
            fg='#95a5a6',
            bg='#2c3e50'
        )
        instructions.pack(pady=10)
    
    def make_move(self, row, col):
        # Check if move is valid
        if self.board[row][col] != '' or self.game_over:
            return
        
        # Make the move
        self.board[row][col] = self.current_player
        self.buttons[row][col].config(
            text=self.current_player,
            fg='#3498db' if self.current_player == 'X' else '#e74c3c',
            state='disabled'
        )
        
        # Check for winner
        winner = self.check_winner()
        if winner:
            self.end_game(winner)
            return
        
        # Check for draw
        if self.is_board_full():
            self.end_game('Draw')
            return
        
        # Switch players
        self.current_player = 'O' if self.current_player == 'X' else 'X'
        self.update_status()
    
    def check_winner(self):
        # Check rows
        for row in self.board:
            if row[0] == row[1] == row[2] != '':
                return row[0]
        
        # Check columns
        for col in range(3):
            if self.board[0][col] == self.board[1][col] == self.board[2][col] != '':
                return self.board[0][col]
        
        # Check diagonals
        if self.board[0][0] == self.board[1][1] == self.board[2][2] != '':
            return self.board[0][0]
        
        if self.board[0][2] == self.board[1][1] == self.board[2][0] != '':
            return self.board[0][2]
        
        return None
    
    def is_board_full(self):
        for row in self.board:
            for cell in row:
                if cell == '':
                    return False
        return True
    
    def end_game(self, result):
        self.game_over = True
        
        if result == 'Draw':
            message = "It's a Draw! 🤝"
            color = '#f39c12'
        else:
            message = f"Player {result} Wins! 🎉"
            color = '#3498db' if result == 'X' else '#e74c3c'
        
        self.status_label.config(text=message, fg=color)
        
        # Disable all buttons
        for i in range(3):
            for j in range(3):
                self.buttons[i][j].config(state='disabled')
        
        # Show winner message
        messagebox.showinfo("Game Over", message)
    
    def update_status(self):
        if not self.game_over:
            self.status_label.config(
                text=f"Player {self.current_player}'s turn",
                fg='#3498db' if self.current_player == 'X' else '#e74c3c'
            )
    
    def new_game(self):
        # Reset game state
        self.board = [['' for _ in range(3)] for _ in range(3)]
        self.current_player = 'X'
        self.game_over = False
        
        # Reset buttons
        for i in range(3):
            for j in range(3):
                self.buttons[i][j].config(
                    text='',
                    bg='#34495e',
                    state='normal'
                )
        
        self.update_status()
    
    def play_vs_computer(self):
        self.new_game()
        # Make computer move after player's move
        self.computer_mode = True
    
    def make_computer_move(self):
        if self.game_over or self.current_player == 'X':
            return
        
        # Find empty spots
        empty_spots = []
        for i in range(3):
            for j in range(3):
                if self.board[i][j] == '':
                    empty_spots.append((i, j))
        
        if empty_spots:
            # Choose random empty spot
            row, col = random.choice(empty_spots)
            # Delay computer move for better UX
            self.root.after(500, lambda: self.make_move(row, col))
    
    def make_move(self, row, col):
        # Check if move is valid
        if self.board[row][col] != '' or self.game_over:
            return
        
        # Make the move
        self.board[row][col] = self.current_player
        self.buttons[row][col].config(
            text=self.current_player,
            fg='#3498db' if self.current_player == 'X' else '#e74c3c',
            state='disabled'
        )
        
        # Check for winner
        winner = self.check_winner()
        if winner:
            self.end_game(winner)
            return
        
        # Check for draw
        if self.is_board_full():
            self.end_game('Draw')
            return
        
        # Switch players
        self.current_player = 'O' if self.current_player == 'X' else 'X'
        self.update_status()
        
        # Computer move if it's computer's turn
        if hasattr(self, 'computer_mode') and self.computer_mode and self.current_player == 'O':
            self.make_computer_move()
    
    def run(self):
        self.root.mainloop()

# Run the game
if __name__ == "__main__":
    print("🎮 Starting Tic Tac Toe Game!")
    print("Features:")
    print("✓ Two player mode")
    print("✓ Play against computer")
    print("✓ Clean modern interface")
    print("✓ Easy controls")
    print("\nHave fun playing! 🎉")
    
    game = TicTacToe()
    game.run()