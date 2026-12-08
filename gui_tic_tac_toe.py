"""
TIC-TAC-TOE SOFTWARE MODEL
GUI: Tkinter
Data structure: 3 x 3 two-dimensional array (nested list)
Modes: Two Players and Human vs Computer

Run:
    python gui_tic_tac_toe.py
"""

import tkinter as tk
from tkinter import messagebox
import random

SIZE = 3
EMPTY = " "


class TicTacToeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic-Tac-Toe | 2D Array Mini Project")
        self.root.geometry("520x700")
        self.root.resizable(False, False)
        self.root.configure(bg="#eef2f7")

        self.board = self.initialize_board()
        self.mode = None
        self.current_player = "X"
        self.game_over = True
        self.buttons = []

        self.build_interface()
        self.refresh_board()

    # -------- ARRAY OPERATIONS --------

    def initialize_board(self):
        """Operation 1: Initialize a 3 x 3 two-dimensional array."""
        return [[EMPTY for _ in range(SIZE)] for _ in range(SIZE)]

    def validate_move(self, row, col):
        """Operation 2: Validate index range and cell availability."""
        return (
            0 <= row < SIZE
            and 0 <= col < SIZE
            and self.board[row][col] == EMPTY
        )

    def insert_move(self, row, col, symbol):
        """Operation 3: Insert a symbol into an empty array position."""
        if not self.validate_move(row, col):
            return False
        self.board[row][col] = symbol
        return True

    def search_position(self, row, col):
        """Operation 4: Retrieve the value at a selected array position."""
        if 0 <= row < SIZE and 0 <= col < SIZE:
            return self.board[row][col]
        return None

    def check_winner(self):
        """Operation 5: Check rows, columns and both diagonals."""
        for row in range(SIZE):
            if self.board[row][0] != EMPTY and self.board[row][0] == self.board[row][1] == self.board[row][2]:
                return self.board[row][0]

        for col in range(SIZE):
            if self.board[0][col] != EMPTY and self.board[0][col] == self.board[1][col] == self.board[2][col]:
                return self.board[0][col]

        if self.board[0][0] != EMPTY and self.board[0][0] == self.board[1][1] == self.board[2][2]:
            return self.board[0][0]

        if self.board[0][2] != EMPTY and self.board[0][2] == self.board[1][1] == self.board[2][0]:
            return self.board[0][2]

        return None

    def check_draw(self):
        """Operation 6: Check whether all cells are occupied without a winner."""
        return (
            self.check_winner() is None
            and all(self.board[r][c] != EMPTY for r in range(SIZE) for c in range(SIZE))
        )

    def reset_board(self):
        """Operation 7: Reset every cell in the existing 2D array."""
        for row in range(SIZE):
            for col in range(SIZE):
                self.board[row][col] = EMPTY

    # -------- USER INTERFACE --------

    def build_interface(self):
        title = tk.Label(
            self.root, text="TIC-TAC-TOE",
            font=("Segoe UI", 25, "bold"),
            bg="#eef2f7", fg="#172554"
        )
        title.pack(pady=(22, 4))

        subtitle = tk.Label(
            self.root, text="A 2D Array Based Python Mini Project",
            font=("Segoe UI", 10),
            bg="#eef2f7", fg="#526078"
        )
        subtitle.pack(pady=(0, 16))

        mode_frame = tk.Frame(self.root, bg="#eef2f7")
        mode_frame.pack(pady=4)

        tk.Button(
            mode_frame, text="Two Players",
            command=lambda: self.start_game("two"),
            font=("Segoe UI", 11, "bold"),
            bg="#2563eb", fg="white", activebackground="#1d4ed8",
            relief="flat", padx=18, pady=9, cursor="hand2"
        ).grid(row=0, column=0, padx=6)

        tk.Button(
            mode_frame, text="Play vs Computer",
            command=lambda: self.start_game("computer"),
            font=("Segoe UI", 11, "bold"),
            bg="#0f766e", fg="white", activebackground="#115e59",
            relief="flat", padx=18, pady=9, cursor="hand2"
        ).grid(row=0, column=1, padx=6)

        self.status = tk.Label(
            self.root, text="Choose a game mode to begin",
            font=("Segoe UI", 12, "bold"),
            bg="#eef2f7", fg="#334155"
        )
        self.status.pack(pady=15)

        board_frame = tk.Frame(self.root, bg="#cbd5e1", padx=5, pady=5)
        board_frame.pack(pady=5)

        for row in range(SIZE):
            button_row = []
            for col in range(SIZE):
                button = tk.Button(
                    board_frame, text="",
                    font=("Segoe UI", 24, "bold"),
                    width=3, height=1,
                    bg="white", fg="#1e293b",
                    activebackground="#dbeafe",
                    relief="flat", cursor="hand2",
                    command=lambda r=row, c=col: self.cell_clicked(r, c)
                )
                button.grid(row=row, column=col, padx=4, pady=4)
                button_row.append(button)
            self.buttons.append(button_row)

        controls = tk.Frame(self.root, bg="#eef2f7")
        controls.pack(pady=20)

        tk.Button(
            controls, text="Reset Game", command=self.reset_game,
            font=("Segoe UI", 10, "bold"),
            bg="#475569", fg="white", relief="flat",
            padx=16, pady=9, cursor="hand2"
        ).grid(row=0, column=0, padx=5)

        tk.Button(
            controls, text="Instructions", command=self.show_instructions,
            font=("Segoe UI", 10, "bold"),
            bg="#64748b", fg="white", relief="flat",
            padx=16, pady=9, cursor="hand2"
        ).grid(row=0, column=1, padx=5)

        tk.Button(
            controls, text="Exit", command=self.root.destroy,
            font=("Segoe UI", 10, "bold"),
            bg="#b91c1c", fg="white", relief="flat",
            padx=16, pady=9, cursor="hand2"
        ).grid(row=0, column=2, padx=5)

        self.info = tk.Label(
            self.root,
            text="Board positions are represented by row and column indices 0–2.",
            font=("Segoe UI", 9),
            bg="#eef2f7", fg="#64748b",
            wraplength=450
        )
        self.info.pack(pady=5)

    def refresh_board(self):
        for row in range(SIZE):
            for col in range(SIZE):
                value = self.search_position(row, col)
                self.buttons[row][col].config(
                    text="" if value == EMPTY else value,
                    state="normal" if not self.game_over and value == EMPTY else "disabled",
                    disabledforeground="#2563eb" if value == "X" else "#0f766e",
                    bg="#ffffff" if value == EMPTY else "#e2e8f0"
                )

    def start_game(self, mode):
        self.mode = mode
        self.reset_board()
        self.current_player = "X"
        self.game_over = False
        self.info.config(
            text="Two-player mode: X and O take turns." if mode == "two"
            else "Computer mode: You are X; the computer is O."
        )
        self.update_status()
        self.refresh_board()

    def update_status(self):
        if self.mode == "computer":
            message = "Your turn (X)" if self.current_player == "X" else "Computer's turn (O)"
        else:
            message = f"Player {self.current_player}'s turn"
        self.status.config(text=message)

    def cell_clicked(self, row, col):
        if self.game_over or self.mode is None:
            return

        if not self.insert_move(row, col, self.current_player):
            messagebox.showwarning("Invalid Move", "This position is already occupied.")
            return

        self.refresh_board()
        if self.finish_if_needed():
            return

        if self.mode == "computer":
            self.current_player = "O"
            self.update_status()
            self.root.after(450, self.computer_move)
        else:
            self.current_player = "O" if self.current_player == "X" else "X"
            self.update_status()

    def finish_if_needed(self):
        winner = self.check_winner()
        if winner:
            self.game_over = True
            self.refresh_board()
            if self.mode == "computer":
                message = "You win!" if winner == "X" else "Computer wins!"
            else:
                message = f"Player {winner} wins!"
            self.status.config(text=message)
            messagebox.showinfo("Game Over", message)
            return True

        if self.check_draw():
            self.game_over = True
            self.refresh_board()
            self.status.config(text="It's a draw!")
            messagebox.showinfo("Game Over", "The game ended in a draw.")
            return True

        return False

    # -------- COMPUTER STRATEGY --------

    def find_winning_move(self, symbol):
        for row in range(SIZE):
            for col in range(SIZE):
                if self.board[row][col] == EMPTY:
                    self.board[row][col] = symbol
                    wins = self.check_winner() == symbol
                    self.board[row][col] = EMPTY
                    if wins:
                        return row, col
        return None

    def computer_move(self):
        if self.game_over:
            return

        position = self.find_winning_move("O")
        if position is None:
            position = self.find_winning_move("X")

        if position is None and self.board[1][1] == EMPTY:
            position = (1, 1)

        if position is None:
            corners = [(0, 0), (0, 2), (2, 0), (2, 2)]
            free_corners = [(r, c) for r, c in corners if self.board[r][c] == EMPTY]
            if free_corners:
                position = random.choice(free_corners)

        if position is None:
            free_cells = [
                (r, c) for r in range(SIZE) for c in range(SIZE)
                if self.board[r][c] == EMPTY
            ]
            if free_cells:
                position = random.choice(free_cells)

        if position is not None:
            row, col = position
            self.insert_move(row, col, "O")
            self.refresh_board()

        if not self.finish_if_needed():
            self.current_player = "X"
            self.update_status()

    # -------- MENU ACTIONS --------

    def reset_game(self):
        self.reset_board()
        self.current_player = "X"
        self.game_over = True
        self.mode = None
        self.status.config(text="Board reset. Choose a game mode to begin.")
        self.info.config(text="The 3 x 3 array has been cleared.")
        self.refresh_board()

    def show_instructions(self):
        messagebox.showinfo(
            "Instructions",
            "1. Choose Two Players or Play vs Computer.\\n"
            "2. Click an empty square to place your symbol.\\n"
            "3. Three matching symbols in a row, column or diagonal win.\\n"
            "4. A full board without a winner is a draw.\\n"
            "5. Use Reset Game to clear the board."
        )


def main():
    root = tk.Tk()
    TicTacToeApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
