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
    

def main():
    pass