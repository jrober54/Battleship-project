from board import Board
from ship import Ship

def create_fleet():
    return [Ship("Aircraft Carrier", 5, "Scan"),
            Ship("Battleship", 4, "Double Shot"),
            Ship("Cruiser", 3, "Repair"),
            Ship("Submarine", 3, "Sonar"),
            Ship("Destroyer", 2, "Dodge")]

def display_enemy_board(board):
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
    print(f"\n{player_name}, place your ships!")
    
    for ship in create_fleet():
        while True:
            board.display_board()
            
            print(f"\nPlace your {ship.name} (size {ship.size})")
            
            row_input = input("Enter row (A-J): ").upper()
            colu_input = input("Enter column (1-10): ")
            direction = input("Enter direction (H/V): ").upper()
            
            if len(row_input) != 1 or row_input not in "ABCDEFGHIJ":
                print("Invalid Column. Try again.")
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
    ships = set(board.ships.values())
    return bool(ships) and all(ship.check_status() == "Sunk" for ship in ships)

def get_coordinates():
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

def take_turn(player_name, friendly_board, enemy_board):
    print(f"\n{player_name}'s turn!")

    print("\nYour board:")
    friendly_board.display_board()

    print("\nEnemy board:")
    display_enemy_board(enemy_board)

    while True:
        row, colu = get_coordinates()

        if (row, colu) in enemy_board.attacked:
            print("Coordinate already attacked. Try again.")
            continue

        result = enemy_board.receive_attack(row, colu)
        print(result)
        break

def main():
    print("Welcome to Battleship!")

    player1 = input("Enter Player 1's name: ")
    player2 = input("Enter Player 2's name: ")

    board1 = Board()
    board2 = Board()

    place_fleet(player1, board1)

    input("Press Enter to switch players.")
    print("\n" * 50)

    place_fleet(player2, board2)

    input("Press Enter to begin the game.")
    print("\n" * 50)

    while True:
        take_turn(player1, board1, board2)

        if has_lost(board2):
            print(f"{player1} wins!")
            break

        input("Press Enter to switch players.")
        print("\n" * 50)

        take_turn(player2, board2, board1)

        if has_lost(board1):
            print(f"{player2} wins!")
            break

        input("Press Enter to switch players.")
        print("\n" * 50)


if __name__ == "__main__":
    main()
    pass
