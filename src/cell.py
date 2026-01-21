class Cell:
    def __init__(self, x: int, y: int, is_mine: bool = False):
        """
        Initializes a single cell on the Minesweeper board.
        :param x: The row coordinate of the cell.
        :param y: The column coordinate of the cell.
        :param is_mine: True if the cell contains a mine, False otherwise.
        """
        self.x = x
        self.y = y
        self.is_mine = is_mine
        self.is_revealed = False
        self.is_flagged = False
        self.neighbor_mines_count = 0

    def set_neighbor_mines_count(self, count: int):
        """
        Sets the count of neighboring mines for this cell.
        :param count: The number of mines in adjacent cells.
        """
        self.neighbor_mines_count = count

    def toggle_flag(self) -> bool:
        """
        Toggles the flagged state of the cell.
        A cell can only be flagged/unflagged if it's not already revealed.
        :return: True if the flag state changed, False otherwise.
        """
        if not self.is_revealed:
            self.is_flagged = not self.is_flagged
            return True
        return False

    def reveal(self) -> bool:
        """
        Reveals the cell.
        A cell can only be revealed if it's not already revealed and not flagged.
        :return: True if the cell was successfully revealed, False otherwise.
        """
        if not self.is_revealed and not self.is_flagged:
            self.is_revealed = True
            return True
        return False

    def is_empty_cell(self) -> bool:
        """
        Checks if the cell is empty (no mine and no neighboring mines).
        This is crucial for recursive reveals.
        :return: True if the cell is empty, False otherwise.
        """
        return not self.is_mine and self.neighbor_mines_count == 0

    def __repr__(self):
        """
        String representation for debugging purposes.
        """
        if self.is_revealed:
            if self.is_mine:
                return "B"
            elif self.neighbor_mines_count > 0:
                return str(self.neighbor_mines_count)
            else:
                return " "
        elif self.is_flagged:
            return "F"
        else:
            return "#"