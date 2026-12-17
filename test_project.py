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

def test_ship_check():
    """Ship goes from Afloat to Damaged to Sunk."""
    ship = Ship("Destroyer", 2, "Dodge")
    assert ship.check_status() == "Afloat"
    ship.hits.add((0,0))
    assert ship.check_status() == "Damaged"
    ship.hits.add((0,1))
    assert ship.check_status() == "Sunk"

def test_submarine_ability():
    """Sonar detects a ship at the edge of the board."""
    enemy_board = Board()
    enemy_ship = Ship("Cruiser", 3, None)
    enemy_board.place_ship(enemy_ship, 8 , 7, "H")

    sub = Ship("Submarine", 3 ,  "Sonar")
    result = sub.activate_ability(target_cords =(8,9), enemy_board=enemy_board)
    assert result["success"] is True
    assert result["message"] == "Sonar Result: Contact made"
    assert sub.ability_used is True
    
def test_sonar_used_twice():
    """A second Sonar use is rejected"""
    enemy_board = Board()
    sub = Ship("Submarine", 3, "Sonar")
    sub.activate_ability(target_cords=(0, 0), enemy_board=enemy_board)
    
    result = sub.activate_ability(target_cords=(0, 0), enemy_board=enemy_board)
    
    assert result["success"] is False
    assert result["message"] == "Submarine's ability has already been used"
