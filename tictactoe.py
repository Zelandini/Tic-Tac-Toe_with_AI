import random

class Board:
    def __init__(self):
        self.board = [[' ' for _ in range(3)] for _ in range(3)]

    def print_board(self):
        print("-" * 9)
        for row in self.board:
            print(f"| {' '.join(row)} |")
        print("-" * 9)

    def is_empty_cell(self, x, y):
        return self.board[x-1][y-1] == ' '

    def place_symbol(self, x, y, symbol):
        self.board[x-1][y-1] = symbol

    def check_status(self):
        # Check rows and columns
        for i in range(3):
            if self.board[i][0] == self.board[i][1] == self.board[i][2] != ' ':
                return False, f"{self.board[i][0]} wins\n"

            if self.board[0][i] == self.board[1][i] == self.board[2][i] != ' ':
                return False, f"{self.board[0][i]} wins\n"

        # Check diagonals
        if self.board[0][0] == self.board[1][1] == self.board[2][2] != ' ':
            return False, f"{self.board[0][0]} wins\n"

        if self.board[0][2] == self.board[1][1] == self.board[2][0] != ' ':
            return False, f"{self.board[0][2]} wins\n"


        # Check for draw
        if all(cell != ' ' for row in self.board for cell in row):
            return False, "Draw\n"

        return True, ""

class Player:
    def __init__(self, symbol):
        self.symbol = symbol

    def make_move(self, board: Board):
        pass


class UserPlayer(Player):
    def make_move(self, board: Board):
        while True:
            try:
                coordinates_input = input("Enter the coordinates: > ").split()
                x, y = int(coordinates_input[0]), int(coordinates_input[1])
                assert x in range(1, 4) and y in range(1, 4)
                if board.is_empty_cell(x, y):
                    board.place_symbol(x, y, self.symbol)
                    return
                else:
                    print("This cell is occupied! Choose another one!")
            except (ValueError, IndexError):
                print("You should enter numbers!")
            except AssertionError:
                print("Coordinates should be from 1 to 3!")

class EasyPlayerAI(Player):
    def make_move(self, board: Board):
        print('Making move level "easy"')
        empty_cells = [(i, j) for i in range(3) for j in range(3) if board.board[i][j] == ' ']
        if empty_cells:
            move = random.choice(empty_cells)
            board.place_symbol(move[0] + 1, move[1] + 1, self.symbol)   # Adjusting for 1-based indexing


class MediumPlayerAI(Player):
    def make_move(self, board: Board):
        print('Making move level "medium"')
        for i in range(3):
            for j in range(3):
                if board.is_empty_cell(i + 1, j + 1):
                    board.place_symbol(i + 1, j + 1, self.symbol)
                    if board.check_status()[0]:
                        board.board[i][j] = ' '  # Undo the move
                    else:
                        print("WOW")
                        return
        print("test")
        for i in range(3):
            for j in range(3):
                if board.is_empty_cell(i + 1, j + 1):
                    board.place_symbol(i + 1, j + 1, "X" if self.symbol == "O" else "O")
                    result = board.check_status()[0]
                    print(result)
                    if not board.check_status()[0]:
                        board.board[i][j] = ' '  # Undo the move
                        board.place_symbol(i + 1, j + 1, self.symbol)
                        return
                    board.board[i][j] = ' '  # Undo the move
        print("test2")
        empty_cells = [(i, j) for i in range(3) for j in range(3) if board.board[i][j] == ' ']
        if empty_cells:
            move = random.choice(empty_cells)
            board.place_symbol(move[0] + 1, move[1] + 1, self.symbol)  # Adjusting for 1-based indexing


class HardPlayerAI(Player):
    def make_move(self, board: Board):
        print('Making move level "hard"')
        best_score = -float('inf')
        best_move = None

        # Loop through all empty cells to find the best starting move
        for i in range(3):
            for j in range(3):
                if board.is_empty_cell(i + 1, j + 1):
                    board.place_symbol(i + 1, j + 1, self.symbol)
                    score = self.minimax(board, 0, False)
                    board.board[i][j] = ' '  # Undo move

                    if score > best_score:
                        best_score = score
                        best_move = (i + 1, j + 1)

        if best_move:
            board.place_symbol(best_move[0], best_move[1], self.symbol)

    def minimax(self, board, depth, is_maximizing):
        # 1. Check if the game is over and return the score
        status, message = board.check_status()
        if not status:
            if "Draw" in message:
                return 0
            # If the winner is 'self.symbol', it's +10; otherwise -10
            return 10 if self.symbol in message else -10

        if is_maximizing:
            best_score = -float('inf')
            for i in range(3):
                for j in range(3):
                    if board.is_empty_cell(i + 1, j + 1):
                        board.place_symbol(i + 1, j + 1, self.symbol)
                        score = self.minimax(board, depth + 1, False)
                        board.board[i][j] = ' '
                        best_score = max(score, best_score)
            return best_score
        else:
            best_score = float('inf')
            opponent_symbol = "O" if self.symbol == "X" else "X"
            for i in range(3):
                for j in range(3):
                    if board.is_empty_cell(i + 1, j + 1):
                        board.place_symbol(i + 1, j + 1, opponent_symbol)
                        score = self.minimax(board, depth + 1, True)
                        board.board[i][j] = ' '
                        best_score = min(score, best_score)
            return best_score


def main():
    is_running = True

    while is_running:
        command = input("Input command: > ").split()
        if not command:
            continue
        if command[0] == "exit":
            is_running = False
        elif command[0] == "start" and len(command) == 3:
            play_match(command[1], command[2])
        else:
            print("Bad parameters!")


def play_match(p1_str, p2_str):
    registry = {'user': UserPlayer, 'easy': EasyPlayerAI, 'medium': MediumPlayerAI, 'hard': HardPlayerAI}

    if p1_str not in registry or p2_str not in registry:
        print("Bad parameters!")
        return

    board = Board()
    player_x = registry[p1_str]("X")
    player_o = registry[p2_str]("O")

    board.print_board()

    players = [player_x, player_o]
    turn = 0
    game_active = True

    while game_active:
        current_player = players[turn % 2]
        current_player.make_move(board)
        board.print_board()
        result, print_ = board.check_status()
        game_active = result
        if not game_active:
            print(print_)
        turn += 1

main()