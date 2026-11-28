#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "pillow>=11.0.0",
# ]
# ///
"""Two-player Tic-Tac-Toe (XOX) game with Tkinter."""

from pathlib import Path
from tkinter import BOTTOM, Button, IntVar, Label, Menu, Radiobutton, Tk, Toplevel, messagebox

from PIL import ImageTk

APP_DIR = Path(__file__).resolve().parent

EMPTY = 0
GREEN = 5
YELLOW = 7


class ColorDialog:
    def __init__(self, parent: Tk) -> None:
        self.selected = YELLOW
        self.top = Toplevel(parent)
        self.top.title("Starting Player")
        self.top.transient(parent)
        self.top.grab_set()

        Label(self.top, text="Pick starting color:", padx=20, pady=8).pack()
        choice = IntVar(value=YELLOW)

        Radiobutton(self.top, text="Yellow", variable=choice, value=YELLOW).pack()
        Radiobutton(self.top, text="Green", variable=choice, value=GREEN).pack()

        def confirm() -> None:
            self.selected = choice.get()
            self.top.destroy()

        Button(self.top, text="OK", width=10, command=confirm).pack(pady=8)


class GameButton:
    def __init__(self, index: int, master: Tk, image: ImageTk.PhotoImage, on_click) -> None:
        self.index = index
        self.row, self.column = divmod(index, 3)
        self.view = Button(
            master,
            command=lambda: on_click(self.index),
            bg="gray",
            width=200,
            height=150,
            image=image,
        )
        self.view.grid(row=self.row, column=self.column)


class XOXTwoPlayerGame:
    def __init__(self, root: Tk) -> None:
        self.root = root
        self.root.title("XOX Game — 2 Players (Tkinter)")

        dialog = ColorDialog(self.root)
        self.root.wait_window(dialog.top)
        self.current_move = dialog.selected

        self.yellow_points = 0
        self.green_points = 0
        self.board: list[list[int]] = []
        self.buttons: list[GameButton] = []

        self.empty_icon = ImageTk.PhotoImage(file=APP_DIR / "empty.png")
        self.green_icon = ImageTk.PhotoImage(file=APP_DIR / "green.png")
        self.yellow_icon = ImageTk.PhotoImage(file=APP_DIR / "yellow.png")

        menubar = Menu(self.root)
        menubar.add_command(label="NEW GAME", command=self.start_game)
        menubar.add_command(label="POINTS", command=self.show_points)
        menubar.add_command(label="EXIT", command=self.root.quit)
        self.root.config(menu=menubar)

        self.start_game()

    def start_game(self) -> None:
        for btn in self.buttons:
            btn.view.destroy()

        self.board = [[EMPTY] * 3 for _ in range(3)]
        self.buttons = [
            GameButton(i, self.root, self.empty_icon, self.player_move) for i in range(9)
        ]

    def check_winner(self) -> int:
        for i in range(3):
            if self.board[0][i] == self.board[1][i] == self.board[2][i] != EMPTY:
                return self.board[0][i]
            if self.board[i][0] == self.board[i][1] == self.board[i][2] != EMPTY:
                return self.board[i][0]
        if self.board[0][0] == self.board[1][1] == self.board[2][2] != EMPTY:
            return self.board[0][0]
        if self.board[0][2] == self.board[1][1] == self.board[2][0] != EMPTY:
            return self.board[0][2]
        return EMPTY

    def is_board_full(self) -> bool:
        return all(cell != EMPTY for row in self.board for cell in row)

    def end_round(self, message: str) -> None:
        messagebox.showinfo("End of Game", message)
        self.start_game()

    def player_move(self, index: int) -> None:
        r, c = divmod(index, 3)
        if self.board[r][c] != EMPTY:
            messagebox.showerror("Error", "Wrong Move!")
            return

        self.board[r][c] = self.current_move
        icon = self.green_icon if self.current_move == GREEN else self.yellow_icon
        self.buttons[index].view.configure(image=icon)

        winner = self.check_winner()
        if winner == YELLOW:
            self.yellow_points += 1
            self.end_round("YELLOW wins, Congratulations!")
            return
        if winner == GREEN:
            self.green_points += 1
            self.end_round("GREEN wins, Congratulations!")
            return
        if self.is_board_full():
            self.end_round("DEUCE!!!")
            return

        self.current_move = GREEN if self.current_move == YELLOW else YELLOW

    def show_points(self) -> None:
        win = Toplevel(self.root)
        win.title("Scoreboard")
        Label(win, text="Scoreboard", font=("Arial", 12, "bold"), padx=30, pady=10).pack()
        Label(win, text=f"GREEN: {self.green_points}", pady=5).pack()
        Label(win, text=f"YELLOW: {self.yellow_points}", pady=5).pack()
        Button(win, text="CLOSE", command=win.destroy).pack(side=BOTTOM, pady=10)


def main() -> None:
    root = Tk()
    XOXTwoPlayerGame(root)
    root.mainloop()


if __name__ == "__main__":
    main()
