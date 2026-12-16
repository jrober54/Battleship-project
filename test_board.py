import pytest
from board import Board
from ship import Ship

def test_valid_ship_placement():
    """Test that a ship can be placed horizontally"""
    board = Board()
    ship = Ship("Cruiser", 3, "Repair")
    
    result = board.place_ship(ship, 0, 0, "H")
    
    assert result is True
    assert board.grid[0][0] == "S"
    assert board.grid[0][1] == "S"
    assert board.grid[0][2] == "S"
    
