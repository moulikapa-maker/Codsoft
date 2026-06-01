def print_board(board):
    for row in board:
        print(" | ".join(row))
        print("-" * 9)

def check_winner(board, player):
    for row in board:
        if all(s == player for s in row):
            return True
    for col in range(3):
        if all(board[row][col] == player for row in range(3)):
            return True
    if all(board[i][i] == player for i in range(3)):
        return True
    if all(board[i][2-i] == player for i in range(3)):
        return True
    return False

def minimax(board, is_maximizing):
    if check_winner(board, "O"):
        return 1
    if check_winner(board, "X"):
        return -1
    if all(board[i][j] != " " for i in range(3) for j in range(3)):
        return 0
    if is_maximizing:
        best = -1000
        for i in range(3):
            for j in range(3):
                if board[i][j] == " ":
                    board[i][j] = "O"
                    best = max(best, minimax(board, False))
                    board[i][j] = " "
        return best
    else:
        best = 1000
        for i in range(3):
            for j in range(3):
                if board[i][j] == " ":
                    board[i][j] = "X"
                    best = min(best, minimax(board, True))
                    board[i][j] = " "
        return best

def ai_move(board):
    best_val = -1000
    move = (-1, -1)
    for i in range(3):
        for j in range(3):
            if board[i][j] == " ":
                board[i][j] = "O"
                move_val = minimax(board, False)
                board[i][j] = " "
                if move_val > best_val:
                    best_val = move_val
                    move = (i, j)
    board[move[0]][move[1]] = "O"

board = [[" "]*3 for _ in range(3)]
print("You = X, AI = O")
print("Enter row and column (0-2)")

while True:
    print_board(board)
    row = int(input("Your row: "))
    col = int(input("Your col: "))
    if board[row][col] != " ":
        print("Invalid move!")
        continue
    board[row][col] = "X"
    if check_winner(board, "X"):
        print_board(board)
        print("You win!")
        break
    if all(board[i][j] != " " for i in range(3) for j in range(3)):
        print("Draw!")
        break
    ai_move(board)
    if check_winner(board, "O"):
        print_board(board)
        print("AI wins!")
        break
