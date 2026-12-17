# Team-4-Battleship-Game
A two-player Battleship game developed with Python for INST326 Group Project at
the University of Maryland, College Park. 

# Team Members
- Christopher Velasquez
- Daniel Awkward
- Joshuel Robinson
- Jackson Roberts

1. Project Files

main.py: Runs our game, manages players turns, ship placements, attacks, and special abilities.

board.py: Creates and manages the 10x10 game board, displays the grid, and validates coordinates on the board.

ship.py: Defines our ships, tracks their health, and manages
their special abilities.

player.py: Contains the player class and related player functionality

test_board.py: Contains board-related tests or demonstrations

contributions.csv: Records each of our team members contributions to the project, claimed techniques, and Git commits implemented

2. How To Run The Program
- Download or clone our projects repository.
- Open a terminal and navigat to the project folder.
- Run the following command here:
python main.py
*If your computer/laptop uses python3, then run:
python3 main.py

3. How To Play Our Game

Battleship is a two-player game where each player attempts to sink all five of their opponent's ships first.

Starting Game:
- Enter each player's name when prompter on screen
- Players take turns place five of their ships onto the 10x10 board
- Enter a row from A-J, a column from 1-10, and a direction of your ship either H (horizontally) or V (vertically)
- Invalid coordinates, directions, overlapping ships, or placements that extend beyond the boards limitations will be rejected and prompted to try again. 

Taking Turns Between Players:
- At the beginning of each turn, the current players board and the opponenets board are displayed
- Choose between A to attack or B to use the ships special ability
- When choosing the ships special ability, players must specify which ship they are selecting
- When attacking, eneter a row and column to target an opponents area.
-Coordinates that have already been attacked, hit, or missed cannot be selected again. 
- Players are prompted to press Enter whe finished so the next player can take their turn without seeing the previous players board on the screen. 

Understanding the Board:
- (#) represents an empty space/water or an opponents ship
- S represents one of your own ships
- X represents a successful hit on your ship or the opponents ship
- 0 represents that the attack has been missed
Opponents ships that have not been hit remain hidden, but successful hits and missed attacks remain visible on the opponents board. 

Special Abilities:
Each ship has a unique abilitiy that they are able to use once per game:
- Aircraft Carrier - Scan: Searches three consectuive squares horizontally or vertically from the enemy's ships 
- Battleship - Double Shot: Attakcs two different coordinates in one single turn
- Cruiser - Repair: Repairs one hit from a damanged ship
- Submarine - Sonar: Searches by a 2x2 radius for enemy ships nearby
- Destroyer - Dodge: Automatically avoids an incoming enemy attack
The game will display a message after attacks and abilities to indicate if an attack has hit, missed, was dodged, or the ship has sunk completly.

Winning:
The game ends when one players loses all of their five ships. The other player is announced as the winner of the game. 

4. Annotated Bibliography

    Milton Bradley Company. (1990). Battleship [Game instructions]. https://www.hasbro.com/common/instruct/Battleship.PDF

6. Contribution Record

Daniel Awkward:
- created place_ship and receive_attack functions within board.py
- created get_coordinates, main and take_turn functions within main.py

Christopher Velasquez:
- created __init__ in Board class, display_board, and valid_coordinates within board.py
- created create_fleet, display_enemy_board, place_fleet, has_lost, use_ability, abd switch_players functions within main.py

Jackson Roberts:
- created __init__ in Ship class
- created check_status, activate_ability