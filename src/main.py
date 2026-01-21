"""
******************
 Name: Roy Carmelli
 ID: not gonna give it to you ;)
 Assignment: ass7
*******************
"""

import tkinter as tk
from tkinter import messagebox
from board import Board


class Minesweeper:
    def __init__(self, root: tk.Tk, size: int, bomb_count: int):
        self.root = root
        self.size = size
        self.bomb_count = bomb_count
        self.game_over = False
        self.win_condition_met = False

        self.board = Board(size, bomb_count)
        self.buttons = []

        self.unrevealed_non_mine_cells = (self.size * self.size) - self.bomb_count

        self._create_widgets()
        self.root.title("Minesweeper")

    def _create_widgets(self):
        """
        Creates the Tkinter buttons for each cell on the board.
        This function was provided as a template in the assignment.
        """
        for x_coord in range(self.board.size):
            row = []
            for y_coord in range(self.board.size):
                btn = tk.Button(self.root, width=4, height=2, bg="light gray")

                btn.bind("<Button-1>", lambda e, cell_x=x_coord, cell_y=y_coord: self._reveal_cell(cell_x, cell_y))
                btn.bind("<Button-3>", lambda e, cell_x=x_coord, cell_y=y_coord: self._toggle_flag(cell_x, cell_y))

                btn.grid(row=x_coord, column=y_coord)
                row.append(btn)
            self.buttons.append(row)

    def _reveal_cell(self, x: int, y: int):
        """
        Handles a left-click event on a cell.
        Reveals the cell, checks for mines, and manages recursive reveals.
        """
        if self.game_over:
            return

        cell = self.board.get_cell(x, y)
        if cell.is_revealed or cell.is_flagged:
            return

        if cell.is_mine:
            cell.is_revealed = True
            self._update_button_appearance(x, y)
            self.game_over = True
            messagebox.showinfo("Game Over", "You hit a bomb!")
            self._reveal_all_bombs()
            return

        if cell.reveal():
            self.unrevealed_non_mine_cells -= 1
            self._update_button_appearance(x, y)

            if cell.is_empty_cell():
                # Call the new helper method to explore neighbors
                self._explore_neighbors(x, y)

        self._check_win_condition()

    def _toggle_flag(self, x: int, y: int):
        """
        Handles a right-click event on a cell.
        Toggles the flag state of the cell's button.
        """
        if self.game_over:
            return

        cell = self.board.get_cell(x, y)
        if cell.toggle_flag():
            self._update_button_appearance(x, y)

    def _update_button_appearance(self, x: int, y: int):
        """
        Updates the visual state of a Tkinter button based on its corresponding cell's state.
        """
        cell = self.board.get_cell(x, y)
        button = self.buttons[x][y]

        if cell.is_revealed:
            button.config(state=tk.DISABLED)
            if cell.is_mine:
                button.config(text="B", bg="red")
            elif cell.neighbor_mines_count > 0:
                button.config(text=str(cell.neighbor_mines_count), bg="white")
            else:
                button.config(text="", bg="white")
        elif cell.is_flagged:
            button.config(text="F", bg="yellow")
        else:
            button.config(text="", bg="light gray")

    def _reveal_recursive(self, x: int, y: int):
        """
        Recursively reveals empty cells and their neighbors if they are also empty.
        This function's logic is based on the template provided in the assignment,
        adapted to use our Cell object's properties.
        """
        cell = self.board.get_cell(x, y)

        # Condition to stop recursion:
        # If the cell is already revealed, OR it contains a mine, OR it's flagged.
        if cell.is_revealed or cell.is_mine or cell.is_flagged:
            return

        # If we reach here, the cell is not revealed, not a mine, and not flagged.
        # Now, reveal it directly (mark as revealed and update count).
        cell.is_revealed = True
        self.unrevealed_non_mine_cells -= 1
        self._update_button_appearance(x, y)

        # If the newly revealed cell has 0 neighboring mines,
        # then explore its neighbors recursively.
        if cell.neighbor_mines_count == 0:
            # Call the new helper method to explore neighbors
            self._explore_neighbors(x, y)

    def _explore_neighbors(self, x: int, y: int):
        """
        Helper method to iterate through a cell's neighbors and attempt to reveal them recursively.
        This extracts duplicated logic from _reveal_cell and _reveal_recursive.
        :param x: The row coordinate of the cell whose neighbors are to be explored.
        :param y: The column coordinate of the cell whose neighbors are to be explored.
        """
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if dr == 0 and dc == 0:
                    continue

                neighbor_r, neighbor_c = x + dr, y + dc
                if 0 <= neighbor_r < self.size and 0 <= neighbor_c < self.size:
                    self._reveal_recursive(neighbor_r, neighbor_c)

    def _check_win_condition(self):
        """
        Determines if the player has won the game (all non-mine cells are revealed).
        """
        if self.unrevealed_non_mine_cells == 0 and not self.game_over:
            self.game_over = True
            self.win_condition_met = True
            messagebox.showinfo("Congratulations!", "You won the game!")
            self._reveal_all_bombs()

    def _reveal_all_bombs(self):
        """
        Exposes all bomb locations on the board upon game conclusion (win or lose).
        Also disables all board buttons to prevent further interaction.
        """
        for r in range(self.size):
            for c in range(self.size):
                cell = self.board.get_cell(r, c)
                if cell.is_mine:
                    cell.is_revealed = True
                self._update_button_appearance(r, c)

        for row_of_buttons in self.buttons:
            for btn in row_of_buttons:
                btn.config(state=tk.DISABLED)


if __name__ == "__main__":
    s = int(input("Enter the size of the board: "))
    b = int(input("Enter the number of bombs: "))

    if b >= s * s:
        print("Number of bombs too high, reducing it to half the cells.")
        b = (s * s) // 2

    root = tk.Tk()
    game = Minesweeper(root, size=s, bomb_count=b)
    root.mainloop()