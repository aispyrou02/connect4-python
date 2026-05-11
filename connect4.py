import tkinter as tk
from tkinter import messagebox

ROWS = 6
COLS = 7
CELL_SIZE = 80

EMPTY = 0
PLAYER_1 = 1
PLAYER_2 = 2

COLORS = {
    EMPTY: "white",
    PLAYER_1: "red",
    PLAYER_2: "yellow"
}


class Connect4:
    def __init__(self, root):
        self.root = root
        self.root.title("Connect 4 - 2 Player")

        self.board = [[EMPTY for _ in range(COLS)] for _ in range(ROWS)]
        self.current_player = PLAYER_1
        self.game_over = False

        self.status_label = tk.Label(
            root,
            text="Player 1's turn",
            font=("Arial", 18, "bold")
        )
        self.status_label.pack(pady=10)

        self.canvas = tk.Canvas(
            root,
            width=COLS * CELL_SIZE,
            height=ROWS * CELL_SIZE,
            bg="blue"
        )
        self.canvas.pack()

        self.canvas.bind("<Button-1>", self.handle_click)

        self.reset_button = tk.Button(
            root,
            text="Restart Game",
            font=("Arial", 14),
            command=self.reset_game
        )
        self.reset_button.pack(pady=10)

        self.draw_board()

    def draw_board(self):
        self.canvas.delete("all")

        for row in range(ROWS):
            for col in range(COLS):
                x1 = col * CELL_SIZE + 8
                y1 = row * CELL_SIZE + 8
                x2 = x1 + CELL_SIZE - 16
                y2 = y1 + CELL_SIZE - 16

                value = self.board[row][col]

                self.canvas.create_oval(
                    x1, y1, x2, y2,
                    fill=COLORS[value],
                    outline="black",
                    width=2
                )

    def handle_click(self, event):
        if self.game_over:
            return

        col = event.x // CELL_SIZE

        if col < 0 or col >= COLS:
            return

        row = self.get_available_row(col)

        if row is None:
            messagebox.showwarning("Column Full", "This column is full.")
            return

        self.board[row][col] = self.current_player
        self.draw_board()

        if self.check_winner(row, col):
            self.game_over = True
            self.status_label.config(text=f"Player {self.current_player} wins!")
            messagebox.showinfo("Game Over", f"Player {self.current_player} wins!")
            return

        if self.is_draw():
            self.game_over = True
            self.status_label.config(text="It's a draw!")
            messagebox.showinfo("Game Over", "It's a draw!")
            return

        self.switch_player()

    def get_available_row(self, col):
        for row in range(ROWS - 1, -1, -1):
            if self.board[row][col] == EMPTY:
                return row
        return None

    def switch_player(self):
        if self.current_player == PLAYER_1:
            self.current_player = PLAYER_2
        else:
            self.current_player = PLAYER_1

        self.status_label.config(text=f"Player {self.current_player}'s turn")

    def check_winner(self, row, col):
        player = self.board[row][col]

        directions = [
            (0, 1),   # horizontal
            (1, 0),   # vertical
            (1, 1),   # diagonal down-right
            (1, -1)   # diagonal down-left
        ]

        for row_dir, col_dir in directions:
            count = 1

            count += self.count_direction(row, col, row_dir, col_dir, player)
            count += self.count_direction(row, col, -row_dir, -col_dir, player)

            if count >= 4:
                return True

        return False

    def count_direction(self, row, col, row_dir, col_dir, player):
        count = 0

        r = row + row_dir
        c = col + col_dir

        while 0 <= r < ROWS and 0 <= c < COLS and self.board[r][c] == player:
            count += 1
            r += row_dir
            c += col_dir

        return count

    def is_draw(self):
        for col in range(COLS):
            if self.board[0][col] == EMPTY:
                return False
        return True

    def reset_game(self):
        self.board = [[EMPTY for _ in range(COLS)] for _ in range(ROWS)]
        self.current_player = PLAYER_1
        self.game_over = False
        self.status_label.config(text="Player 1's turn")
        self.draw_board()


if __name__ == "__main__":
    root = tk.Tk()
    app = Connect4(root)
    root.mainloop()