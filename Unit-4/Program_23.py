# You: X, computer: O
board = [" "] * 9
LINES = [(0,1,2), (3,4,5), (6,7,8), (0,3,6), (1,4,7), (2,5,8), (0,4,8), (2,4,6)]

def winner():
    for a, b, c in LINES:
        if board[a] != " " and board[a] == board[b] == board[c]:
            return board[a]
    return "draw" if " " not in board else None

def minimax(is_max):
    w = winner()
    if w:
        return {"O": 1, "X": -1, "draw": 0}[w]
    scores = []
    for i in range(9):
        if board[i] == " ":
            board[i] = "O" if is_max else "X"
            scores.append(minimax(not is_max))
            board[i] = " "
    return max(scores) if is_max else min(scores)

def best_move():
    def score(i):
        board[i] = "O"
        s = minimax(False)
        board[i] = " "
        return s
    return max((i for i in range(9) if board[i] == " "), key=score)

def show():
    for r in range(0, 9, 3):
        print(" | ".join(board[r:r+3]))
    print()

while not winner():
    move = input("Your move (1-9): ")
    if not (move.isdigit() and 1 <= int(move) <= 9 and board[int(move)-1] == " "):
        print("Invalid move")
        continue
    board[int(move)-1] = "X"
    if not winner():
        board[best_move()] = "O"
    show()

w = winner()
print("Draw" if w == "draw" else f"{w} wins")