import pytest
from board import Board
from ship import Ship

def test_ship_check():
    ship = Ship("Destroyer", 2, "Dodge")
    assert ship.check_status() == "Afloat"
    ship.hits.add((0,0))
    assert ship.check_status() == "Damaged"
    ship.hits.add((0,1))
    assert ship.check_status() == "Sunk"

def test_submarine_ability():
    enemy_board = Board()
    enemy_ship = Ship("Cruiser", 3, None)
    enemy_board.place_ship(enemy_ship, 8 , 7, "H")

    sub = Ship("Submarine", 3 ,  "Sonar")
    result = sub.activate_ability(target_cords =(8,9), enemy_board=enemy_board)
    assert result["success"] is True
    assert result["message"] == "Sonar Result: Contact made"
    assert sub.ability_used is True

