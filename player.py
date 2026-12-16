from board import Board

class Player:

    def __init__(self, name):
        self.name = name
        self.board = Board()

    def place_ship(self, ship, row, colu, orientation):
        return self.board.place_ship(ship, row, colu, orientation)

    def attack(self, enemy, row, colu):
        return enemy.board.receive_attack(row, colu)

    def get_ships(self):
        return set(self.board.ships.values())

    def has_lost(self):
        ships = self.get_ships()

        return bool(ships) and all(
            ship.check_status() == "Sunk" for ship in ships
        )

    def display_board(self):
        self.board.display_board()

    def get_available_abilities(self):
        return [
            ship for ship in self.get_ships()
            if ship.check_status() != "Sunk"
            and not ship.ability_used
            and ship.name != "Destroyer"
        ]
