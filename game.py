import json
from ship import Ship
from player import Player


class Game:
    """Manage the players, turns, and outcome of a two-player game"""


    def __init__(self, player1_name, player2_name):
        """   Create two players and initialize the game state.

        Primary author: Joshuel Robinson
        Technique 11: Composition of two custom classes.
        
        """
        self.player1 = Player(player1_name)
        self.player2 = Player(player2_name)
        self.active_player = self.player1
        self.game_over = False
        self.winner = None

    def switch_turn(self):
        """Switch the active player unless the game has ended.

        Primary author: Joshuel Robinson
        """
        if self.game_over:
            return None

        if self.active_player is self.player1:
            self.active_player = self.player2
        else:
            self.active_player = self.player1

        return self.active_player

    def check_winner(self):
        """Record and return the winner, or None while play continues.

        Primary author: Joshuel Robinson
        """
        if self.game_over:
            return self.winner

        if self.player1.has_lost():
            self.winner = self.player2
        elif self.player2.has_lost():
            self.winner = self.player1
        else:
            return None

        self.game_over = True
        return self.winner

    def resolve_turn(self, row, colu):
        """Validate a normal attack and update the game state.

        Primary author: Joshuel Robinson
        """
        if self.game_over:
            return {
                "success": False,
                "message": "The game is already over."
            }

        if not self.player1.get_ships() or not self.player2.get_ships():
            return {
                "success": False,
                "message": "Both players need a fleet first."
            }

        if self.active_player is self.player1:
            opponent = self.player2
        else:
            opponent = self.player1

        if not opponent.board.valid_coordinates(row, colu):
            return {
                "success": False,
                "message": "Invalid coordinates. Try again."
            }

        if (row, colu) in opponent.board.attacked:
            return {
                "success": False,
                "message": "Coordinate already attacked. Try again."
            }

        message = self.active_player.attack(opponent, row, colu)
        self.check_winner()

        if not self.game_over:
            self.switch_turn()

        return {"success": True, "message": message}
def load_fleet(filename="fleet.json"):
    """Read ship data, validate it, and create a new fleet.

    Primary author: Joshuel Robinson
    Technique 12: JSON loading using json.load().
    """
    with open(filename, "r", encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, list) or not data:
        raise ValueError("Fleet data must be a nonempty list.")

    fleet = []
    names = set()

    for item in data:
        if not isinstance(item, dict):
            raise ValueError("Each ship must be a dictionary.")

        name = item.get("name")
        size = item.get("size")
        ability = item.get("ability")

        if not isinstance(name, str) or not name.strip():
            raise ValueError("Each ship needs a name.")

        if not isinstance(ability, str) or not ability.strip():
            raise ValueError("Each ship needs an ability.")

        if type(size) is not int or not 1 <= size <= 10:
            raise ValueError("Ship size must be an integer from 1 to 10.")

        name = name.strip()
        ability = ability.strip()

        if name in names:
            raise ValueError(f"Duplicate ship name: {name}")

        names.add(name)
        fleet.append(Ship(name, size, ability))

    return fleet