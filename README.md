# Tic-Tac-Toe Game

A command-line implementation of Tic-Tac-Toe with multiple AI difficulty levels and human player support.

## Features

- Play against another human or AI opponents
- Three AI difficulty levels: Easy, Medium, and Hard
- Clean command-line interface
- Support for various player combinations

## How to Run

```bash
python tictactoe.py
```

## Commands

Once the game starts, you'll see a prompt where you can enter commands:

### Start a Game
```
start [player1] [player2]
```

**Player options:**
- `user` - Human player
- `easy` - Easy AI (random moves)
- `medium` - Medium AI (blocks opponent wins and tries to win)
- `hard` - Hard AI (uses minimax algorithm, unbeatable)

**Examples:**
```
start user user        # Two human players
start user easy        # Human vs Easy AI
start medium hard      # Medium AI vs Hard AI
start user hard        # Human vs Hard AI
```

### Exit the Game
```
exit
```

## Gameplay

### Board Coordinates
The board uses a coordinate system from 1 to 3 for both rows and columns:

```
   1   2   3
1  _  |  _ |  _
2  _  |  _ |  _
3  _  |  _ |  _
```

### Making Moves (Human Players)
When it's your turn, enter coordinates as two numbers separated by a space:
```
Enter the coordinates: > 2 2
```
This places your symbol in the center of the board.

### Winning Conditions
- Get three of your symbols in a row (horizontal, vertical, or diagonal)
- The game ends in a draw if the board is full with no winner

## AI Difficulty Levels

### Easy
Makes completely random moves from available empty cells.

### Medium
- Tries to win if possible on the current turn
- Blocks the opponent from winning on their next turn
- Otherwise makes a random move

### Hard
Uses the minimax algorithm to play optimally. This AI is unbeatable and will always win or draw.

## Example Session

```
Input command: > start user medium
---------
|       |
|       |
|       |
---------
Enter the coordinates: > 2 2
---------
|       |
|   X   |
|       |
---------
Making move level "medium"
---------
|       |
|   X   |
| O     |
---------
...
```

## Code Structure

- **Board**: Manages the game board state and checks for win conditions
- **Player**: Base class for all player types
- **UserPlayer**: Handles human player input
- **EasyPlayerAI**: Random move AI
- **MediumPlayerAI**: Tactical AI with basic strategy
- **HardPlayerAI**: Optimal AI using minimax algorithm

## Requirements

- Python 3.x
- No external dependencies required
