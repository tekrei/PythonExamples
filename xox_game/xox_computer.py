#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "pillow>=11.0.0",
# ]
# ///
"""Tic-Tac-Toe (XOX) game against the computer using Tkinter."""

from pathlib import Path
from tkinter import Button, Menu, Tk, messagebox
from PIL import ImageTk

APP_DIR = Path(__file__).resolve().parent

EMPTY = 0
PLAYER = 5
COMPUTER = 7


class BoardButton:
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


class XOXComputerGame:
    def __init__(self, root: Tk) -> None:
        self.root = root
        self.root.title("XOX Game — vs Computer (Tkinter)")

        self.empty_face = ImageTk.PhotoImage(file=APP_DIR / "empty.png")
        self.green_face = ImageTk.PhotoImage(file=APP_DIR / "green.png")
        self.yellow_face = ImageTk.PhotoImage(file=APP_DIR / "yellow.png")

        self.board: list[list[int]] = []
        self.buttons: list[BoardButton] = []

        menubar = Menu(self.root)
        menubar.add_command(label="NEW GAME", command=self.start)
        menubar.add_command(label="EXIT", command=self.root.quit)
        self.root.config(menu=menubar)

        self.start()

    def start(self) -> None:
        for btn in self.buttons:
            btn.view.destroy()

        self.board = [[EMPTY] * 3 for _ in range(3)]
        self.buttons = [
            BoardButton(i, self.root, self.empty_face, self.player_move) for i in range(9)
        ]

    @staticmethod
    def check_winner(target_sum: int, board: list[list[int]]) -> bool:
        for i in range(3):
            if sum(board[i]) == target_sum:
                return True
            if board[0][i] + board[1][i] + board[2][i] == target_sum:
                return True
        if board[0][0] + board[1][1] + board[2][2] == target_sum:
            return True
        if board[0][2] + board[1][1] + board[2][0] == target_sum:
            return True
        return False

    def is_board_full(self) -> bool:
        return all(cell != EMPTY for row in self.board for cell in row)

    def end_round(self, message: str) -> None:
        messagebox.showinfo("END OF GAME", message)
        self.start()

    def set_button(self, index: int, who: int) -> None:
        face = self.green_face if who == PLAYER else self.yellow_face
        self.buttons[index].view.configure(image=face)

    def player_move(self, index: int) -> None:
        r, c = divmod(index, 3)
        if self.board[r][c] != EMPTY:
            messagebox.showerror("ERROR", "Wrong Move!")
            return

        self.board[r][c] = PLAYER
        self.set_button(index, PLAYER)

        if self.check_winner(PLAYER * 3, self.board):
            self.end_round("You win! Congratulations!")
            return
        if self.is_board_full():
            self.end_round("DEUCE!!!")
            return

        self.computer_move()

    def computer_move(self) -> None:
        board_copy = [row[:] for row in self.board]
        block_move: tuple[int, int] | None = None
        fallback_move: tuple[int, int] | None = None

        for r in range(3):
            for c in range(3):
                if self.board[r][c] == EMPTY:
                    fallback_move = (r, c)
                    board_copy[r][c] = COMPUTER
                    if self.check_winner(COMPUTER * 3, board_copy):
                        self._apply_computer_move(r, c)
                        return
                    board_copy[r][c] = PLAYER
                    if self.check_winner(PLAYER * 3, board_copy):
                        block_move = (r, c)
                    board_copy[r][c] = EMPTY

        chosen = block_move or fallback_move
        if chosen:
            self._apply_computer_move(*chosen)

    def _apply_computer_move(self, r: int, c: int) -> None:
        self.board[r][c] = COMPUTER
        self.set_button(3 * r + c, COMPUTER)

        if self.check_winner(COMPUTER * 3, self.board):
            self.end_round("You lost!!!")
        elif self.is_board_full():
            self.end_round("DEUCE!!!")


def main() -> None:
    root = Tk()
    XOXComputerGame(root)
    root.mainloop()


if __name__ == "__main__":
    main()
