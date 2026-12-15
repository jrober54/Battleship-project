class Board:
    
    def __init__(self):
        self.size = 10
        self.grid = [["#" for colu in range(self.size)] 
                     for row in range(self.size)]
        self.ships = {}
        self.attacked = set()
        
    def display_board(self):
        print("  ", end="")
        
        for colu in range(1, self.size + 1):
            print(f"{colu:^3}", end="")
        
        print()
        
        for row in range(self.size):
            row_letter = chr(65 + row)
            print(f"{row_letter} ", end="")
            
            for colu in range(self.size):
                print(f"{self.grid[row][colu]:^3}", end="")
        
            print()
    
    def valid_coordinates(self, row, colu):
        if not isinstance(row, int) or isinstance (row, bool):
            return False
        
        if not isinstance(colu, int) or isinstance(colu,bool):
            return False
        
        if row < 0 or row >= self.size:
            return False
        
        if colu < 0 or colu >= self.size:
            return False
        
        return True
    
    def place_ship(self, ship, row, colu, orientation):
        if ship in self.ships.values():
            return False
        
        if orientation not in ("H", "V"):
            return False

        if not self.valid_coordinates(row, colu):
            return False

        coordinates = []

        for i in range(ship.size):
            if orientation == "H":
                r = row
                c = colu + i
            else:
                r = row + i
                c = colu

            if not self.valid_coordinates(r, c):
                return False

            if self.grid[r][c] != "#":
                return False

            coordinates.append((r, c))

        for r, c in coordinates:
            self.grid[r][c] = "S"
            self.ships[(r, c)] = ship

        return True

    def receive_attack(self, row, colu):
        if not self.valid_coordinates(row, colu):
            return "Invalid coordinates"
        
        if (row, colu) in self.attacked:
            return "Coordinate already attacked"
        
        self.attacked.add((row, colu))

        if self.grid[row][colu] == "S":
            ship = self.ships[(row, colu)]
            
            if ship.name == "Destroyer" and not ship.ability_used:
                ship.ability_used = True
                return "Destroyer dodged the attack!"
            
            self.grid[row][colu] = "X"
            ship.hits.add((row, colu))

            status = ship.check_status()

            if status == "Sunk":
                return f"You sunk the {ship.name}!"

            return "Hit!"

        else:
            self.grid[row][colu] = "O"
            return "Miss!"

    