#Create board and ship
from board import Board
from ship import Ship

board = Board()
destroyer = Ship("Destroyer", 2, "Dodge")

board.display_board()

#Place Ship
print(board.place_ship(destroyer, 0, 0, "H"))
board.display_board()

#Invalid placements
cruiser = Ship("Cruiser", 3, "Repair")

print(board.place_ship(cruiser, 0, 1, "H"))

#Place Attack
print(board.receive_attack(0,0))
board.display_board()

#Duplicate Attacks and Misses
print(board.receive_attack(0,0))
print(board.receive_attack(6,6))

#Sinking the Destroyer Ship
print(board.receive_attack(0,1))
board.display_board()