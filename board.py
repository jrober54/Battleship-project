class Board:
    
    def __init__(self):
        self.size = 10
        self.grid = [["." for colu in range(self.size)] 
                     for row in range(self.size)]
   
    def display_board(self):
        print("   ", end="")
        
        for colu in range(1, self.size + 1):
            print(f"{colu:3}", end="")
        
        print()
        
        for row in range(self.size):
            row_letter = chr(65 + row)
            print(f"{row_letter} ", end="")
            
            for colu in range(self.size):
                print(f"{self.grid[row][colu]:3}", end="")
        
            print()
    
    def valid_coordinates(self, row, colu):
        return (isinstance(row, int) and not isinstance (row, bool)
                and isinstance(colu, int) and not isinstance(colu,bool)
                and 0 <= row < self.size
                and 0 <= colu < self.size)
        
    def place_ship(self, ship, row, colu, direction):
        pass

    def receive_attack(self, row, colu):
        pass