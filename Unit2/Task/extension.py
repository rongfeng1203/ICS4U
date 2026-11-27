# Tic-tac-toe using a 2D list. Choose a square numbered 1 to 9.
def display_board(board):
    for row in board:
        print(f"{row[0]} | {row[1]} | {row[2]}")
    print()
#board setup
def check_win(board, player):
    for i in range(3):
        # Check each row and column.
        if board[i][0] == board[i][1] == board[i][2] == player:
            return True
        if board[0][i] == board[1][i] == board[2][i] == player:
            return True
    # Check the main diagonal and the other diagonal.
    if board[0][0] == board[1][1] == board[2][2] == player:
        return True
    if board[0][2] == board[1][1] == board[2][0] == player:
        return True
    return False
board = [["1", "2", "3"], ["4", "5", "6"], ["7", "8", "9"]]
player = "X"
moves = 0
display_board(board)

while moves < 9:# main game loop
    choice = input(f"Player {player}, choose a square (1-9): ")
    if choice not in ["1", "2", "3", "4", "5", "6", "7", "8", "9"]:
        print("Enter a number from 1 to 9.")
        continue#catch errors
    # Convert the square number to a row and column index.
    square = int(choice) - 1
    row, column = square // 3, square % 3
    if board[row][column] in ["X", "O"]:
        print("That square is taken.")
        continue
    board[row][column] = player
    moves += 1
    display_board(board)
    if check_win(board, player):
        print(f"Player {player} wins!")
        break
    if moves == 9:
        print("It's a draw!")
    if player == "X":
        player = "O"
    else:
        player = "X"