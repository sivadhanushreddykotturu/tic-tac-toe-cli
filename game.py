"""Two-player terminal tic-tac-toe."""

WINS = [(0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)]


def show(board):
    for r in range(0, 9, 3):
        print(" | ".join(board[r:r + 3]))
        if r < 6:
            print("---------")


def winner(board):
    for a, b, c in WINS:
        if board[a] != " " and board[a] == board[b] == board[c]:
            return board[a]
    return None


def play():
    board = [" "] * 9
    player = "X"
    for _ in range(9):
        show(board)
        try:
            pos = int(input(f"Player {player}, pick 1-9: ")) - 1
        except ValueError:
            print("Enter a number 1-9.")
            continue
        if pos < 0 or pos > 8 or board[pos] != " ":
            print("That spot is taken or invalid.")
            continue
        board[pos] = player
        if winner(board):
            show(board)
            print(f"Player {player} wins!")
            return
        player = "O" if player == "X" else "X"
    show(board)
    print("It's a draw.")


if __name__ == "__main__":
    play()
