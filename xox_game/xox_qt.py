#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "PySide6>=6.8.0",
# ]
# ///
"""Modern PySide6 (Qt6) Tic-Tac-Toe (XOX) game supporting both 2-Player and vs-Computer modes."""

import sys

from PySide6.QtGui import QFont
from PySide6.QtWidgets import (
    QApplication,
    QComboBox,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class XOXQtWindow(QMainWindow):
    """Complete Qt6 implementation replacing the legacy unfinished GTK version."""

    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("PythonExamples — Qt6 XOX Game")
        self.setFixedSize(460, 360)

        self.current_player = "X"
        self.scores = {"X": 0, "O": 0}
        self.board: list[list[str]] = [[""] * 3 for _ in range(3)]
        self.buttons: list[list[QPushButton]] = []

        self._setup_ui()
        self._update_status()

    def _setup_ui(self) -> None:
        central = QWidget()
        self.setCentralWidget(central)
        root_layout = QHBoxLayout(central)

        info_panel = QVBoxLayout()
        self.mode_combo = QComboBox()
        self.mode_combo.addItems(["vs Computer", "2 Players"])
        self.mode_combo.currentIndexChanged.connect(self.reset_board)

        self.lbl_turn = QLabel()
        self.lbl_turn.setFont(QFont("Sans Serif", 11, QFont.Weight.Bold))

        self.lbl_score_x = QLabel("Player X: 0")
        self.lbl_score_o = QLabel("Player O: 0")

        btn_reset = QPushButton("New Game")
        btn_reset.clicked.connect(self.reset_board)

        btn_exit = QPushButton("Exit")
        btn_exit.clicked.connect(self.close)

        info_panel.addWidget(QLabel("Game Mode:"))
        info_panel.addWidget(self.mode_combo)
        info_panel.addSpacing(12)
        info_panel.addWidget(self.lbl_turn)
        info_panel.addSpacing(12)
        info_panel.addWidget(self.lbl_score_x)
        info_panel.addWidget(self.lbl_score_o)
        info_panel.addStretch()
        info_panel.addWidget(btn_reset)
        info_panel.addWidget(btn_exit)

        grid = QGridLayout()
        grid.setSpacing(6)
        btn_font = QFont("Sans Serif", 22, QFont.Weight.Bold)

        for r in range(3):
            row_buttons: list[QPushButton] = []
            for c in range(3):
                btn = QPushButton("")
                btn.setFixedSize(85, 85)
                btn.setFont(btn_font)
                btn.clicked.connect(lambda _checked=False, row=r, col=c: self._handle_click(row, col))
                grid.addWidget(btn, r, c)
                row_buttons.append(btn)
            self.buttons.append(row_buttons)

        root_layout.addLayout(info_panel, 1)
        root_layout.addLayout(grid, 2)

    def _update_status(self) -> None:
        self.lbl_turn.setText(f"Turn: {self.current_player}")
        self.lbl_score_x.setText(f"Player X: {self.scores['X']}")
        self.lbl_score_o.setText(f"Player O: {self.scores['O']}")

    def reset_board(self) -> None:
        self.board = [[""] * 3 for _ in range(3)]
        self.current_player = "X"
        for r in range(3):
            for c in range(3):
                self.buttons[r][c].setText("")
                self.buttons[r][c].setStyleSheet("")
        self._update_status()

    def _check_winner(self) -> str | None:
        for i in range(3):
            if self.board[i][0] and self.board[i][0] == self.board[i][1] == self.board[i][2]:
                return self.board[i][0]
            if self.board[0][i] and self.board[0][i] == self.board[1][i] == self.board[2][i]:
                return self.board[0][i]
        if self.board[0][0] and self.board[0][0] == self.board[1][1] == self.board[2][2]:
            return self.board[0][0]
        if self.board[0][2] and self.board[0][2] == self.board[1][1] == self.board[2][0]:
            return self.board[0][2]
        return None

    def _is_full(self) -> bool:
        return all(cell != "" for row in self.board for cell in row)

    def _place_mark(self, r: int, c: int, mark: str) -> None:
        self.board[r][c] = mark
        btn = self.buttons[r][c]
        btn.setText(mark)
        color = "#1b7f37" if mark == "X" else "#c27803"
        btn.setStyleSheet(f"color: {color};")

    def _handle_click(self, r: int, c: int) -> None:
        if self.board[r][c] != "":
            return

        self._place_mark(r, c, self.current_player)
        if self._check_round_end():
            return

        self.current_player = "O" if self.current_player == "X" else "X"
        self._update_status()

        if self.mode_combo.currentText() == "vs Computer" and self.current_player == "O":
            self._computer_move()

    def _computer_move(self) -> None:
        block_move: tuple[int, int] | None = None
        fallback_move: tuple[int, int] | None = None

        for r in range(3):
            for c in range(3):
                if self.board[r][c] == "":
                    fallback_move = (r, c)
                    self.board[r][c] = "O"
                    if self._check_winner() == "O":
                        self.board[r][c] = ""
                        self._place_mark(r, c, "O")
                        self._check_round_end()
                        self.current_player = "X"
                        self._update_status()
                        return
                    self.board[r][c] = "X"
                    if self._check_winner() == "X":
                        block_move = (r, c)
                    self.board[r][c] = ""

        move = block_move or fallback_move
        if move:
            self._place_mark(move[0], move[1], "O")
            if self._check_round_end():
                return
            self.current_player = "X"
            self._update_status()

    def _check_round_end(self) -> bool:
        winner = self._check_winner()
        if winner:
            self.scores[winner] += 1
            self._update_status()
            QMessageBox.information(self, "Game Over", f"Player {winner} wins!")
            self.reset_board()
            return True
        if self._is_full():
            QMessageBox.information(self, "Game Over", "It's a draw!")
            self.reset_board()
            return True
        return False


def main() -> None:
    app = QApplication(sys.argv)
    window = XOXQtWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
