# Team-4-Battleship-Game
A two-player Battleship game developed with Python for INST326 Group Project at
the University of Maryland, College Park. 

# Team Members
- Christopher Velasquez
- Daniel Awkward
- Joshuel Robinson
- Jackson Roberts

1. Project Files

- main.py: Runs our game, manages players turns, ship placements, attacks, and special abilities.

- board.py: Creates and manages the 10x10 game board, displays the grid, and validates coordinates on the board.

- ship.py: Defines our ships, tracks their health, and manages
their special abilities.

- player.py: Contains the player class and related player functionality

- game.py: Tracks turns, the winer, and loads the fleet

- test_project.py: Tests for ship placement,  status, and Sonar

- contributions.csv: Records each of our team members contributions to the project, claimed techniques, and Git commits implemented

- fleet.json: Names, sizes, and abilities of the five ships
 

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

5. Testing

Setup: python3 -m pip install pytest
Run from the repository root: python3 -m pytest

Test and What It Checks:
- test_ship_check: If a ship goes from Afloat to Damaged to Sunk
- test_submarine_ability: If Sonar detects a ship at the board's edge
- test_valid_ship_placement: If a ship can be placed horizontally
- 

Manual Case 1: Invalid Input and Recovery
- Start game: place both fleets and begin Player 1's turn first.
- Inputs: 'A', then row '2', column 'A', then row 'A', column '1'.
- Expected output: "Invalid row. Try again." appears. The game asks again for another input, then after new inputs are placed, it fires at A1
- Observed: Pass: The invalid entries, Row A and column A returns a Try again output. After we implement Row A and column 1, we get a valid postion. 

Manual Case 2: Complete gameplay
- Start: both players place ships vertically in row A, in this order:
Aircraft Carrier column 1, Battleship column 2, Cruiser column 3, Submarine column 4, and Destroyer column 5
- Input: player 1 attacks A1-E1, A2-D2, A3-C3, A4-C4, A5, A5 again, and finally B5. Player 2 attacks J1-J10, then I1-I7
- Expected output: The first A5 shot is dodged by Destroyer, and after B5, Player 1 is deemed as the winner.
- Observed: Pass: The first A5 shot printed "Destroyer dodged the attack!", the second attack printed "Hit!" This sank the Destroyer and Player 1 wins.

Limitations:
- Players can scroll up in the terminal to see the previous player's board.

6. Contribution Record

View [contributions.csv](contributions.csv)

7. Significant Algorithm

'Ship.activate_ability' in ship.py decides what an ability does:
- Rejects a request if the ship has been sunk or has already used its ability
- Picks the behavior for the ship: Scan 3 squares in a line, search a 2x2 area, repair a hit ship, or fire two shots. 
- Skips sqaures off the board when it is scanning or searching
- Returns a success value and a message

Working example: Cruiser is at row 8, columns 7-9, Sonar at (8,9) covers (8,9), (8, 10), (9, 9), (9, 10). Column 10 is off the board, so only (8, 9) and (9, 9) will be checked here. (8, 9) holds the ship, so the result is "Sonar Result: Contact made"

8. Grader's Guide
- Python 3.13. The game does not require any extra packages; tests need pytest to be implemented
- Launch: 'python3 main.py'
- Full game walkthrough: View our Manual Case 2 for inputs
- Features: Place ships at the start, then it prompts you to either attack (A) or abilities(B), and Destroyer dodge (first hit on the ship)
- Algorithm: 'Ship.activate_ability' in ship.py, explained above
- Attribution: contributions.csv. Testing: see our teams Testing sections/py's
Known limitations: View our limitations portion in Testing