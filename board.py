class Board:
    
    def __init__(self):
        self.size = 10
        self.grid = [["#" for colu in range(self.size)] 
                     for row in range(self.size)]
   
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

    def place_ship():
        pass

    def receive_attack():
        pass