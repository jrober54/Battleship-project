class Ship:
    """Tracks a battleships status, health points, hit locations, and unique ability
    """
    def __init__(self, name, size, ability):
        """Creates a new ship object with the ships starting statuses
        Techniques used: OOP constructor, set to store unique hits 
        Primary Author: Jackson Roberts"""
        self.name = name
        self.size = size
        self.hp = size
        self.ability = ability
        self.ability_used = False
        self.status = "Afloat"
        self.hits = set()

    def check_status(self):
        """Calculates the ships remaining health based on recorded hits and updates to the different statuses
        Techniques used: OOP instance, set length calculation, conditional statements
        Primary Author: Jackson Roberts """
        self.hp = max(0, self.size - len(self.hits))
        if self.hp == 0:
            self.status = "Sunk"
        elif self.hp < self.size:
            self.status = "Damaged"
        else:
            self.status = "Afloat"
        return self.status
    
    def activate_ability(
            self, 
            target_cords =None, 
            orientation ="H", 
            enemy_board= None,
            friendly_ship=None, 
            friendly_board = None,
    ):
        """Creates and uses the ships unique ability only if the ship has not been sunk or the ability has not been used already
        Techniques used: Dictionaries, sets, loops, conditionals and f strings
        Primary Author: Jackson Roberts"""
        if self.check_status() == "Sunk":
            return {"success": False, "message": f"{self.name} is sunk and cannot use its ability"}
        if self.ability_used:
            return{"success": False, "message": f"{self.name}'s ability has already been used"}

        if self.name == "Aircraft Carrier":
            row, colu = target_cords
            targets = set()

            for i in range(3):
                if orientation == "H":
                    r, c = row, colu + i
                else:
                    r, c = row + i, colu

                if enemy_board.valid_coordinates(r, c):
                    targets.add((r,c))

            detected = set()
            for r, c in targets:
                if enemy_board.grid[r][c] == "S":
                    detected.add((r,c))
            self.ability_used = True
            if detected:
                return{"success": True, "message": f"Scan Result: ship detected at {detected}"}
            else:
                return{"success":True, "message": "Scan Result: no ship detected"}
        
        if self.name == "Submarine":
            row, colu = target_cords
            targets = set()

            for r in range(row, row + 2):
                for c in range(colu, colu + 2):
                   if enemy_board.valid_coordinates(r,c):
                       targets.add((r, c))

            detected = False
            for r, c in targets:
                if enemy_board.grid[r][c] == "S":
                    detected = True

            self.ability_used = True

            if detected:
                return{"success": True, "message": "Sonar Result: Contact made"}
            else:
                return{"success": True, "message": "Sonar Result: no contacts"}

        if self.name == "Cruiser":
            if friendly_ship is None or friendly_ship.check_status() != "Damaged":
                return {"success": False, "message": "Ship can't be repaired "}

            r, c = friendly_ship.hits.pop()
            friendly_ship.check_status()
            if friendly_board is not None:
                friendly_board.grid[r][c] = "S"
            self.ability_used = True

            return {"success": True, "message": f"Repaired 1 hit on {friendly_ship.name}"}

        if self.name == "Battleship":
            if not target_cords or len(set(target_cords)) != 2:
                return {"success": False, "message": "Pick 2 coordinates"}

            results = [enemy_board.receive_attack(r, c) for r, c in target_cords]
            self.ability_used = True
            return {"success": True, "message": f"Battleship firing: {' | '.join(results)}"}

        if self.name == "Destroyer":
            self.ability_used = True
            return{"success": True, "message": "Destroyer dodged the hit "}

         

        