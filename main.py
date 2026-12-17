import json
from board import Board
from ship import Ship
from game import Game, load_fleet

"""Two-Player Battleship game with special ship abilities"""

def create_fleet():
    """Loads the five ships from ships.json and returns them.
    Primary Author: Christopher Velasquez
    Techniques: with statements; json.load()
    """
    return load_fleet()

def display_enemy_board(board):
    """Prints the opponents board with unhit ships hidden.
    Primary author: Christopher Velasquez
    Techniques: f-strings containing expressions
    """
    print("  ", end="")
    
    for colu in range(1, board.size + 1):
        print(f"{colu:^3}", end="")
        
    print()
    
    for row in range(board.size):
        print(f"{chr(65 + row)} ", end="")
        
        for colu in range(board.size):
            cell = board.grid[row][colu]
            
            if cell == "S":
                cell = "#"
                
            print(f"{cell:^3}", end="")
            
        print()    
        
def place_fleet(player_name, board):
    """Ask a player to place each ship until every placement is valid.
    Primary Author: Christopher Velasquez
    Techniques: f-strings containing expressions
    """
    
    print(f"\n{player_name}, place your ships!")
    
    for ship in create_fleet():
        while True:
            board.display_board()
            
            print(f"\nPlace your {ship.name} (size {ship.size})")
            
            row_input = input("Enter row (A-J): ").upper()
            colu_input = input("Enter column (1-10): ")
            direction = input("Enter direction (H/V): ").upper()
            
            if len(row_input) != 1 or row_input not in "ABCDEFGHIJ":
                print("Invalid Row. Try again.")
                continue
            if not colu_input.isdigit() or not 1 <= int(colu_input) <= 10:
                print("Invalid column. Try again.")
                continue
            
            row = ord(row_input) - 65
            colu = int(colu_input) - 1
            
            if board.place_ship(ship, row, colu, direction):
                print(f"{ship.name} placed successfully!")
                break

            print("Invalid placement. Please Try Again.")
            
    print(f"\n{player_name}'s fleet is ready!")
        
def has_lost(board):
    """Return True if every ship on the board is sunk.
    Primary author: Christopher Velasquez
    Techniques: N/A
    """
    ships = set(board.ships.values())
    return bool(ships) and all(ship.check_status() == "Sunk" for ship in ships)

def get_coordinates():
    """Prompts the player for valid coordinates and converts
    them into integer row and column indices.
    Primary Author: Daniel Awkward
    Techniques: string methods, input validation, tuple packing
    """
    while True:
        row = input("Enter row (A-J): ").strip().upper()
        colu = input("Enter column (1-10): ").strip()

        if len(row) != 1 or row not in "ABCDEFGHIJ":
            print("Invalid row. Try again.")
            continue

        if not colu.isdigit() or not 1 <= int(colu) <= 10:
            print("Invalid column. Try again.")
            continue

        return ord(row) - 65, int(colu) - 1
    
def use_ability(friendly_board, enemy_board):
    """Lets the player use one ability. Return True if it has been used.
    Primary Author: Christopher Velasquez
    Techniques: f-string containing expressions
    """
    fleet = []
    for ship in friendly_board.ships.values():
        if ship not in fleet and ship.name != "Destroyer":
            fleet.append(ship)
            
    for ship in fleet:
        print(f"- {ship.name}: {ship.ability}")
        
    name = input("Type the ship's name: ").strip().lower()
    
    for ship in fleet:
        if ship.name.lower() != name:
            continue
        
        if ship.name == "Cruiser":
            target = input("Which ship do you want to repair? ").strip().lower()
            for other in fleet + list(friendly_board.ships.values()):
                if other.name.lower() == target:
                    result = ship.activate_ability(friendly_ship = other, 
                                                   friendly_board = friendly_board)
                    break
            else:
                print("No ship with that name.")
                return False
            
            for row, colu in list(friendly_board.attacked):
                if friendly_board.grid[row][colu] == "S":
                    friendly_board.attacked.remove((row, colu))
        elif ship.name == "Battleship":
            first = get_coordinates()
            second = get_coordinates()
            if (first == second or first in enemy_board.attacked or 
                second in enemy_board.attacked):
                print("Pick 2 different, new squares.")
                return False
            result = ship.activate_ability(target_cords = [first, second],
                                           enemy_board = enemy_board)
        
        else:
            target = get_coordinates()
            direction = "H"
            if ship.name == "Aircraft Carrier":
                direction = input("Direction (H/V): ").strip().upper()
                if direction not in("H", "V"):
                    print("Invalid direction. ")
                    return False
            result = ship.activate_ability(target_cords = target, orientation = direction,
                                           enemy_board = enemy_board)
        
        print(result["message"])
        return result["success"]
    
    print("No ship with that name.")
    return False
    
def take_turn(player_name, friendly_board, enemy_board, game):
    """Displays both boards and allows the player to attack
    a coordinate that has not already been attacked.
    Primary Author: Daniel Awkward
    Techniques: f-strings containing expressions, tuple unpacking,
    set membership
    """
    print(f"\n{player_name}'s turn!")

    print("\nYour board:")
    friendly_board.display_board()

    print("\nEnemy board:")
    display_enemy_board(enemy_board)

    while True:
        action = input("Attack (A) or use Ability (B)? ").strip().upper()
        
        if action == "B":
            if use_ability(friendly_board, enemy_board):
                game.check_winner()
                if not game.game_over:
                     game.switch_turn()
                return

        elif action == "A":
            row, colu = get_coordinates()
            result = game.resolve_turn(row, colu)
            print(result["message"])
            if result["success"]:
                return
        else:    
            print("Enter A or B.")
            
def switch_players(next_player):
    """Pushes the board off screen and waits for the next player to attack.
    Primary author: Christopher Velasquez
    Techniques: f-string containing expressions
    """
    input("Press Enter when you are done.")
    print("\n" * 100)
    input(f"{next_player}, press Enter when ready.")

def main():
    """Initializes both players and their boards, allows fleet
    placement, and alternates turns until a player wins.
    Primary Author: Daniel Awkward
    Techniques: object instantiation, f-strings containing
    expressions, string repetition
    """
    print("Welcome to Battleship!")

    player1 = input("Enter Player 1's name: ")
    player2 = input("Enter Player 2's name: ")

    game = Game(player1, player2)

    board1 = game.player1.board
    board2 = game.player2.board

    place_fleet(player1, board1)
    switch_players(player2)
    
    place_fleet(player2, board2)
    switch_players(player1)

    while True:
        take_turn(player1, board1, board2,game)

        if game.check_winner() is not None:
            print(f"{player1} wins!")
            break

       
        switch_players(game.active_player.name)

        take_turn(player2, board2, board1, game)

        if game.check_winner() is not None:
            print(f"{player2} wins!")
            break

        
        switch_players(game.active_player.name)

if __name__ == "__main__":
    main()
    pass
