
import tkinter as tk
import random


class Game2048:

    def __init__(self, root):

        self.root = root
        self.root.title("2048 Game")
        self.root.geometry("420x560")
        self.root.configure(bg="#faf8ef")
        self.root.resizable(False, False)

        self.score = 0
        self.won = False
        self.over = False

        self.board = [[0 for _ in range(4)] for _ in range(4)]

        self.colors = {
            0: "#cdc1b4",
            2: "#eee4da",
            4: "#ede0c8",
            8: "#f2b179",
            16: "#f59563",
            32: "#f67c5f",
            64: "#f65e3b",
            128: "#edcf72",
            256: "#edcc61",
            512: "#edc850",
            1024: "#edc53f",
            2048: "#edc22e"
        }

        # Game title
        self.title_label = tk.Label(
            root,
            text="2048 GAME",
            font=("Arial", 28, "bold"),
            bg="#faf8ef",
            fg="#776e65"
        )
        self.title_label.pack(pady=10)

        # Score display
        self.score_label = tk.Label(
            root,
            text="Score: 0",
            font=("Arial", 18, "bold"),
            bg="#faf8ef",
            fg="#776e65"
        )
        self.score_label.pack(pady=5)

        # Game board
        self.frame = tk.Frame(root, bg="#bbada0")
        self.frame.pack(pady=15)

        self.cells = []

        for i in range(4):
            row = []

            for j in range(4):

                label = tk.Label(
                    self.frame,
                    text="",
                    width=5,
                    height=2,
                    font=("Arial", 22, "bold"),
                    bg="#cdc1b4",
                    fg="#776e65"
                )

                label.grid(
                    row=i,
                    column=j,
                    padx=5,
                    pady=5
                )

                row.append(label)

            self.cells.append(row)

        # Game message
        self.message_label = tk.Label(
            root,
            text="Use Arrow Keys to Play",
            font=("Arial", 13, "bold"),
            bg="#faf8ef",
            fg="#776e65"
        )
        self.message_label.pack(pady=5)

        # Restart button
        self.restart_button = tk.Button(
            root,
            text="Restart Game",
            font=("Arial", 14, "bold"),
            bg="#8f7a66",
            fg="white",
            command=self.restart
        )
        self.restart_button.pack(pady=10)

        # Keyboard controls
        self.root.bind("<Left>", self.move_left)
        self.root.bind("<Right>", self.move_right)
        self.root.bind("<Up>", self.move_up)
        self.root.bind("<Down>", self.move_down)

        # Start game
        self.add_number()
        self.add_number()
        self.update_board()

    # Add random number
    def add_number(self):

        empty = []

        for i in range(4):
            for j in range(4):

                if self.board[i][j] == 0:
                    empty.append((i, j))

        if empty:
            i, j = random.choice(empty)
            self.board[i][j] = random.choice([2, 2, 2, 4])

    # Update game display
    def update_board(self):

        for i in range(4):
            for j in range(4):

                value = self.board[i][j]

                self.cells[i][j].config(
                    text=str(value) if value else "",
                    bg=self.colors.get(value, "#3c3a32"),
                    fg="#776e65" if value <= 4 else "white"
                )

        self.score_label.config(
            text="Score: " + str(self.score)
        )

    # Merge equal numbers
    def merge(self, row):

        row = [x for x in row if x != 0]

        for i in range(len(row) - 1):

            if row[i] == row[i + 1]:

                row[i] *= 2
                self.score += row[i]
                row[i + 1] = 0

        row = [x for x in row if x != 0]

        return row + [0] * (4 - len(row))

    # Move left
    def move_left(self, event=None):

        if self.over or self.won:
            return

        old = [row[:] for row in self.board]

        for i in range(4):
            self.board[i] = self.merge(self.board[i])

        self.after_move(old)

    # Move right
    def move_right(self, event=None):

        if self.over or self.won:
            return

        old = [row[:] for row in self.board]

        for i in range(4):
            self.board[i] = self.merge(
                self.board[i][::-1]
            )[::-1]

        self.after_move(old)

    # Move up
    def move_up(self, event=None):

        if self.over or self.won:
            return

        old = [row[:] for row in self.board]

        for j in range(4):

            column = [
                self.board[i][j] for i in range(4)
            ]

            column = self.merge(column)

            for i in range(4):
                self.board[i][j] = column[i]

        self.after_move(old)

    # Move down
    def move_down(self, event=None):

        if self.over or self.won:
            return

        old = [row[:] for row in self.board]

        for j in range(4):

            column = [
                self.board[i][j] for i in range(4)
            ]

            column = self.merge(
                column[::-1]
            )[::-1]

            for i in range(4):
                self.board[i][j] = column[i]

        self.after_move(old)

    # Check after every move
    def after_move(self, old):

        if old != self.board:

            self.add_number()

        self.update_board()

        if self.has_won():

            self.won = True
            self.message_label.config(
                text="Congratulations! You reached 2048!"
            )

        elif self.no_moves():

            self.over = True
            self.message_label.config(
                text="Game Over! No more moves."
            )

    # Check winning condition
    def has_won(self):

        return any(
            2048 in row for row in self.board
        )

    # Check game over condition
    def no_moves(self):

        for i in range(4):
            for j in range(4):

                if self.board[i][j] == 0:
                    return False

                if (
                    j < 3
                    and self.board[i][j] == self.board[i][j + 1]
                ):
                    return False

                if (
                    i < 3
                    and self.board[i][j] == self.board[i + 1][j]
                ):
                    return False

        return True

    # Restart game
    def restart(self):

        self.score = 0
        self.won = False
        self.over = False

        self.board = [
            [0 for _ in range(4)]
            for _ in range(4)
        ]

        self.message_label.config(
            text="Use Arrow Keys to Play"
        )

        self.add_number()
        self.add_number()
        self.update_board()


# Main program
root = tk.Tk()

game = Game2048(root)

root.mainloop()
