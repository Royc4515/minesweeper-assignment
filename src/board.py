from cell import Cell
import random


class Board:
    def __init__(self, size: int, bomb_count: int):
        """
        Initializes the game board.
        :param size: The size of the square board (e.g., size=10 means 10x10 board).
        :param bomb_count: The number of bombs to place on the board.
        """
        self.size = size
        self.bomb_count = bomb_count
        self.cells = []  # This will be our 2D grid of Cell objects

        self._create_cells()
        self._place_bombs()
        self._calculate_neighbor_mines()

    def _create_cells(self):
        """
        Sets up the initial grid of Cell objects, all non-mine initially.
        """
        for r in range(self.size):
            row = []
            for c in range(self.size):
                row.append(Cell(r, c))
            self.cells.append(row)

    def _place_bombs(self):
        """
        Randomly distributes bombs across the board.
        Ensures the exact number of bombs specified by bomb_count are placed.
        """
        all_possible_locations = []
        for r in range(self.size):
            for c in range(self.size):
                all_possible_locations.append((r, c))

        bomb_locations = random.sample(all_possible_locations, self.bomb_count)

        for r, c in bomb_locations:
            cell = self.cells[r][c]
            cell.is_mine = True

    def _calculate_neighbor_mines(self):
        """
        Computes and sets the count of adjacent mines for each non-bomb cell.
        """
        neighbor_offsets = [
            (-1, -1), (-1, 0), (-1, 1),
            (0, -1), (0, 1),
            (1, -1), (1, 0), (1, 1)
        ]

        for row in range(self.size):
            for col in range(self.size):
                current_cell = self.cells[row][col]

                if current_cell.is_mine:
                    continue

                mines_around_count = 0

                for d_row, d_col in neighbor_offsets:
                    neighbor_row = row + d_row
                    neighbor_col = col + d_col

                    if 0 <= neighbor_row < self.size and 0 <= neighbor_col < self.size:
                        neighbor_cell = self.cells[neighbor_row][neighbor_col]
                        if neighbor_cell.is_mine:
                            mines_around_count += 1

                current_cell.set_neighbor_mines_count(mines_around_count)

    def get_cell(self, x: int, y: int) -> Cell:
        """
        Retrieves the Cell object at the specified coordinates.
        Includes basic bounds checking.
        """
        if 0 <= x < self.size and 0 <= y < self.size:
            return self.cells[x][y]
        raise IndexError(f"Coordinates ({x},{y}) are out of board bounds (0 to {self.size - 1}).")

    def __repr__(self):
        """
        Provides a string representation of the board for debugging.
        Shows bomb locations ('B') or neighbor counts/empty spaces.
        """
        board_str = ""
        for r in range(self.size):
            for c in range(self.size):
                cell = self.cells[r][c]
                # For debugging the board setup, show the actual state (mine or count)
                if cell.is_mine:
                    board_str += "B "
                elif cell.neighbor_mines_count > 0:
                    board_str += str(cell.neighbor_mines_count) + " "
                else:
                    board_str += "  "  # Two spaces for alignment with single-digit numbers
            board_str += "\n"
        return board_str