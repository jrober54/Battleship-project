class Ship:
    def __init__(self, name, size, ability):
        self.name = name
        self.size = size
        self.hp = size
        self.ability = ability
        self.ability_used = False
        self.status = "Afloat"
        self.hits = set()

    def check_status(self):
        self.hp = max(0, self.size - len(self.hits))
        if self.hp == 0:
            self.status = "Sunk"
        elif self.hp < self.size:
            self.status = "Damaged"
        else:
            self.status = "Undamaged"
        return self.status
    
    def activate_ability(
            self, 
            target_cords =None, 
            orientation ="H", 
            opponent_ship_cords= None,
            friendly_ship=None, 
            board_size = 10,
    ):
        if self.check_status() == "Sunk":
            return {"success": False, "message": f"{self.name} is sunk and cannout use its ability"}
        if self.ability_used:
            return{"success": False, "message": f"{self.name}'s ability has already been used"}
        opponent_cords = set(enemy_board.keys()) if enemy_board else set()

        if self.name == "Aircraft Carrier":
           targets = set()

           for i in range(3):
               if direction == "H":
                   r, c = row, colu + i
               else:
                   r, c = row + i, colu

               if opponent_cords.valid_cords(r, c):
                   targets.add((r, c))

        detected = set()
        for r, c in targets:
            if enemy_board.grid[r][c]== "S":
                detected.add((r,c))

        self.ability_used = True
         

        