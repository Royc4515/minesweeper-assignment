import unittest
from cell import Cell
from board import Board
import random


class TestCell(unittest.TestCase):
    """
    Comprehensive tests for the Cell class functionality.
    """

    def test_initialization(self):
        """Test if a non-mine cell is initialized correctly."""
        cell = Cell(0, 0, is_mine=False)
        self.assertEqual(cell.x, 0)
        self.assertEqual(cell.y, 0)
        self.assertFalse(cell.is_mine)
        self.assertFalse(cell.is_revealed)
        self.assertFalse(cell.is_flagged)
        self.assertEqual(cell.neighbor_mines_count, 0)

    def test_mine_cell_initialization(self):
        """Test if a mine cell is initialized correctly."""
        mine_cell = Cell(1, 2, is_mine=True)
        self.assertTrue(mine_cell.is_mine)
        self.assertFalse(mine_cell.is_revealed)
        self.assertFalse(mine_cell.is_flagged)
        self.assertEqual(mine_cell.neighbor_mines_count, 0)

    def test_set_neighbor_mines_count(self):
        """Test setting the neighbor mines count with various values."""
        cell = Cell(0, 0)
        cell.set_neighbor_mines_count(3)
        self.assertEqual(cell.neighbor_mines_count, 3)
        cell.set_neighbor_mines_count(0)
        self.assertEqual(cell.neighbor_mines_count, 0)
        cell.set_neighbor_mines_count(8)  # Max possible neighbors
        self.assertEqual(cell.neighbor_mines_count, 8)

    def test_toggle_flag(self):
        """Test flagging and unflagging a cell, including edge cases."""
        cell = Cell(0, 0)
        self.assertFalse(cell.is_flagged, "Cell should start unflagged.")

        # Flagging
        result = cell.toggle_flag()
        self.assertTrue(result, "Flagging should return True for a successful toggle.")
        self.assertTrue(cell.is_flagged, "Cell should be flagged after first toggle.")

        # Unflagging
        result = cell.toggle_flag()
        self.assertTrue(result, "Unflagging should return True for a successful toggle.")
        self.assertFalse(cell.is_flagged, "Cell should be unflagged after second toggle.")

        # Try to flag a revealed cell (should fail)
        cell.reveal()
        self.assertTrue(cell.is_revealed, "Cell should be revealed for this test case.")
        result = cell.toggle_flag()
        self.assertFalse(result, "Flagging a revealed cell should return False.")
        self.assertFalse(cell.is_flagged, "Revealed cell should remain unflagged.")

    def test_reveal(self):
        """Test revealing a cell, including edge cases."""
        cell = Cell(0, 0)
        self.assertFalse(cell.is_revealed, "Cell should start unrevealed.")

        # First reveal
        result = cell.reveal()
        self.assertTrue(result, "First reveal should return True.")
        self.assertTrue(cell.is_revealed, "Cell should be revealed after first successful reveal.")

        # Subsequent reveal (should fail)
        result = cell.reveal()
        self.assertFalse(result, "Revealing an already revealed cell should return False.")

        # Try to reveal a flagged cell (should fail)
        flagged_cell = Cell(1, 1)
        flagged_cell.toggle_flag()
        self.assertTrue(flagged_cell.is_flagged, "Cell should be flagged for this test case.")
        result = flagged_cell.reveal()
        self.assertFalse(result, "Revealing a flagged cell should return False.")
        self.assertFalse(flagged_cell.is_revealed, "Flagged cell should remain unrevealed.")

    def test_reveal_mine(self):
        """Test revealing a mine cell (should still return True from Cell.reveal)."""
        mine_cell = Cell(0, 0, is_mine=True)
        result = mine_cell.reveal()
        self.assertTrue(result, "Revealing a mine should still return True at the Cell level.")
        self.assertTrue(mine_cell.is_revealed, "Mine cell should be marked as revealed.")

    def test_is_empty_cell(self):
        """Test identifying empty cells based on mine status and neighbor count."""
        # Truly empty cell
        empty_cell = Cell(0, 0)
        empty_cell.set_neighbor_mines_count(0)
        self.assertTrue(empty_cell.is_empty_cell(), "Cell with no mine and 0 neighbors should be empty.")

        # Cell with a mine
        mine_cell = Cell(0, 1, is_mine=True)
        mine_cell.set_neighbor_mines_count(0)  # Should still not be empty
        self.assertFalse(mine_cell.is_empty_cell(), "Cell with a mine should not be empty.")

        # Cell with neighbors
        numbered_cell = Cell(0, 2)
        numbered_cell.set_neighbor_mines_count(1)
        self.assertFalse(numbered_cell.is_empty_cell(), "Cell with neighbors should not be empty.")


class TestBoard(unittest.TestCase):
    """
    Comprehensive tests for the Board class functionality.
    """

    def test_board_initialization_dimensions(self):
        """Test board creation and grid dimensions."""
        size = 5
        bomb_count = 3
        board = Board(size, bomb_count)

        self.assertEqual(board.size, size, "Board size should match initialization.")
        self.assertEqual(board.bomb_count, bomb_count, "Bomb count should match initialization.")
        self.assertEqual(len(board.cells), size, "Board should have correct number of rows.")
        self.assertEqual(len(board.cells[0]), size, "Each row should have correct number of columns.")

        self.assertIsInstance(board.cells[0][0], Cell, "All grid elements should be Cell objects.")

    def test_place_bombs_count(self):
        """Test if the correct number of bombs are placed."""
        size = 10
        bomb_count = 15
        random.seed(123)  # Use a fixed seed for reproducible random tests
        board = Board(size, bomb_count)

        mines_found = 0
        for r in range(size):
            for c in range(size):
                if board.get_cell(r, c).is_mine:
                    mines_found += 1
        self.assertEqual(mines_found, bomb_count, "The exact number of bombs should be placed.")

    def test_place_bombs_uniqueness(self):
        """Test if all placed bombs are in unique locations."""
        size = 5
        bomb_count = 10
        random.seed(123)
        board = Board(size, bomb_count)

        mine_locations = []
        for r in range(size):
            for c in range(size):
                if board.get_cell(r, c).is_mine:
                    mine_locations.append((r, c))
        self.assertEqual(len(set(mine_locations)), bomb_count, "All bomb locations should be unique.")

    def test_calculate_neighbor_mines_simple(self):
        """
        Test neighbor mine calculation with a simple, predictable bomb layout.
        Board:
        B 1 0
        1 1 0
        0 0 0
        """
        size = 3
        board = Board(size, 0)  # Create empty board, will place bombs manually
        board.cells[0][0].is_mine = True  # Place a bomb at (0,0)

        board._calculate_neighbor_mines()

        self.assertEqual(board.get_cell(0, 0).neighbor_mines_count, 0,
                         "Mine cell should have 0 neighbor count (irrelevant).")
        self.assertEqual(board.get_cell(0, 1).neighbor_mines_count, 1, "Cell (0,1) should have 1 neighbor mine.")
        self.assertEqual(board.get_cell(0, 2).neighbor_mines_count, 0, "Cell (0,2) should have 0 neighbor mines.")
        self.assertEqual(board.get_cell(1, 0).neighbor_mines_count, 1, "Cell (1,0) should have 1 neighbor mine.")
        self.assertEqual(board.get_cell(1, 1).neighbor_mines_count, 1, "Cell (1,1) should have 1 neighbor mine.")
        self.assertEqual(board.get_cell(1, 2).neighbor_mines_count, 0, "Cell (1,2) should have 0 neighbor mines.")
        self.assertEqual(board.get_cell(2, 0).neighbor_mines_count, 0, "Cell (2,0) should have 0 neighbor mines.")
        self.assertEqual(board.get_cell(2, 1).neighbor_mines_count, 0, "Cell (2,1) should have 0 neighbor mines.")
        self.assertEqual(board.get_cell(2, 2).neighbor_mines_count, 0, "Cell (2,2) should have 0 neighbor mines.")

    def test_calculate_neighbor_mines_complex(self):
        """
        Test neighbor mine calculation with a complex bomb layout.
        This tests a cross-pattern of bombs where the non-bomb cells are surrounded.
        Board:
        B _ B
        _ B _
        B _ B
        """
        size = 3
        board = Board(size, 0)
        # Manually place bombs to form a cross pattern
        board.cells[0][0].is_mine = True
        board.cells[0][2].is_mine = True
        board.cells[1][1].is_mine = True  # Center bomb
        board.cells[2][0].is_mine = True
        board.cells[2][2].is_mine = True

        board._calculate_neighbor_mines()

        # Cell (0,1): Neighbors are (0,0)-B, (0,2)-B, (1,0)-_, (1,1)-B, (1,2)-_
        # Expected: 3 bombs
        self.assertEqual(board.get_cell(0, 1).neighbor_mines_count, 3, "Cell (0,1) should have 3 neighbor mines.")

        # Cell (1,0): Neighbors are (0,0)-B, (0,1)-_, (1,1)-B, (2,0)-B, (2,1)-_
        # Expected: 3 bombs
        self.assertEqual(board.get_cell(1, 0).neighbor_mines_count, 3, "Cell (1,0) should have 3 neighbor mines.")

        # Cell (1,2): Neighbors are (0,1)-_, (0,2)-B, (1,1)-B, (2,1)-_, (2,2)-B
        # Expected: 3 bombs
        self.assertEqual(board.get_cell(1, 2).neighbor_mines_count, 3, "Cell (1,2) should have 3 neighbor mines.")

        # Cell (2,1): Neighbors are (1,0)-_, (1,1)-B, (1,2)-_, (2,0)-B, (2,2)-B
        # Expected: 3 bombs
        self.assertEqual(board.get_cell(2, 1).neighbor_mines_count, 3, "Cell (2,1) should have 3 neighbor mines.")

    def test_calculate_neighbor_mines_full_board(self):
        """
        Test neighbor mine calculation on a board where nearly all cells are bombs.
        This tests a practical edge case for board generation.
        Board:
        B B
        B _
        """
        size = 2
        board = Board(size, 0)  # Create empty board, will place bombs manually
        board.cells[0][0].is_mine = True
        board.cells[0][1].is_mine = True
        board.cells[1][0].is_mine = True
        # (1,1) is the only non-mine cell

        board._calculate_neighbor_mines()

        # Cell (1,1) should be surrounded by 3 bombs: (0,0), (0,1), (1,0)
        self.assertEqual(board.get_cell(1, 1).neighbor_mines_count, 3, "Cell (1,1) should be surrounded by 3 bombs.")

    def test_get_cell_bounds_checking(self):
        """Test get_cell method with valid and invalid coordinates."""
        size = 5
        board = Board(size, 0)  # Create any board

        # Valid access
        self.assertIsInstance(board.get_cell(0, 0), Cell, "Should return Cell object for valid coords (0,0).")
        self.assertIsInstance(board.get_cell(size - 1, size - 1), Cell,
                              "Should return Cell object for valid max coords.")

        # Invalid access (should raise IndexError)
        with self.assertRaises(IndexError, msg="Accessing out-of-bounds row (-1) should raise IndexError."):
            board.get_cell(-1, 0)
        with self.assertRaises(IndexError, msg="Accessing out-of-bounds row (size) should raise IndexError."):
            board.get_cell(size, 0)
        with self.assertRaises(IndexError, msg="Accessing out-of-bounds col (-1) should raise IndexError."):
            board.get_cell(0, -1)
        with self.assertRaises(IndexError, msg="Accessing out-of-bounds col (size) should raise IndexError."):
            board.get_cell(0, size)
        with self.assertRaises(IndexError,
                               msg="Accessing out-of-bounds diagonal (size, size) should raise IndexError."):
            board.get_cell(size, size)

    # New tests for various board and bomb counts
    def test_small_board_no_bombs(self):
        """Test a very small board with no bombs."""
        size = 1
        bomb_count = 0
        board = Board(size, bomb_count)
        self.assertEqual(board.size, size)
        self.assertEqual(board.bomb_count, bomb_count)
        self.assertEqual(board.get_cell(0, 0).neighbor_mines_count, 0)
        self.assertFalse(board.get_cell(0, 0).is_mine)

    def test_small_board_one_bomb(self):
        """Test a very small board with exactly one bomb."""
        size = 1
        bomb_count = 1
        random.seed(42)  # Ensure reproducible bomb placement
        board = Board(size, bomb_count)
        self.assertEqual(board.size, size)
        self.assertEqual(board.bomb_count, bomb_count)
        self.assertTrue(board.get_cell(0, 0).is_mine)

    def test_large_board_dimensions(self):
        """Test a large board's dimensions."""
        size = 50
        bomb_count = 200
        # This test checks if the Board object can be created for large sizes
        # without immediate errors. Deeper checks are done by other tests.
        try:
            board = Board(size, bomb_count)
            self.assertEqual(board.size, size)
            self.assertEqual(len(board.cells), size)
            self.assertEqual(len(board.cells[0]), size)
        except Exception as e:
            self.fail(f"Large board initialization failed: {e}")

    def test_board_with_max_bombs_minus_one(self):
        """
        Test a board where almost all cells are bombs, verifying neighbor count for the single non-mine cell.
        The non-mine cell's location is random, so we must calculate its expected neighbor count.
        """
        size = 4
        bomb_count = (size * size) - 1  # One non-bomb cell
        random.seed(1234)  # For reproducibility
        board = Board(size, bomb_count)

        non_mine_cells = [(r, c) for r in range(size) for c in range(size) if not board.get_cell(r, c).is_mine]
        self.assertEqual(len(non_mine_cells), 1, "Should have exactly one non-mine cell.")

        r_nm, c_nm = non_mine_cells[0]  # Get the coordinates of the single non-mine cell

        # Calculate expected number of bomb neighbors based on its position:
        expected_neighbor_bombs = 0
        # Iterate over all 8 potential relative neighbor positions
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if dr == 0 and dc == 0:
                    continue  # Skip the cell itself

                neighbor_r, neighbor_c = r_nm + dr, c_nm + dc

                # If neighbor is within bounds and is a mine, increment count
                # In this test setup, ALL cells are bombs EXCEPT for (r_nm, c_nm) itself.
                # So, if a neighbor is within bounds, it MUST be a bomb.
                if 0 <= neighbor_r < size and 0 <= neighbor_c < size:
                    expected_neighbor_bombs += 1

        # Assert that the actual count matches the dynamically calculated expected count
        self.assertEqual(board.get_cell(r_nm, c_nm).neighbor_mines_count, expected_neighbor_bombs,
                         f"The single non-mine cell at ({r_nm},{c_nm}) should have {expected_neighbor_bombs} bomb neighbors.")


if __name__ == '__main__':
    unittest.main(argv=['first-arg-is-ignored'], exit=False)