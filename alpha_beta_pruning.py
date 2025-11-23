import math


# Function to print the board
def print_board(board):
    for row in [board[i:i + 3] for i in range(0, 9, 3)]:
        print("|".join(row))
    print()


# Check for winner
def check_winner(board):
    win_states = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Cols
        [0, 4, 8], [2, 4, 6]  # Diags
    ]
    for state in win_states:
        if board[state[0]] == board[state[1]] == board[state[2]] != " ":
            return board[state[0]]
    if " " not in board:
        return "Tie"
    return None


# Alpha-Beta Minimax Algorithm
def alpha_beta(board, depth, alpha, beta, maximizing_player):
    winner = check_winner(board)
    if winner == "X":
        return 1
    elif winner == "O":
        return -1
    elif winner == "Tie":
        return 0

    if maximizing_player:
        max_eval = -math.inf
        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                eval = alpha_beta(board, depth + 1, alpha, beta, False)
                board[i] = " "
                max_eval = max(max_eval, eval)
                alpha = max(alpha, eval)
                if beta <= alpha:
                    break
        return max_eval
    else:
        min_eval = math.inf
        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                eval = alpha_beta(board, depth + 1, alpha, beta, True)
                board[i] = " "
                min_eval = min(min_eval, eval)
                beta = min(beta, eval)
                if beta <= alpha:
                    break
        return min_eval


# Find best move for AI (X)
def best_move(board):
    best_val = -math.inf
    move = -1
    for i in range(9):
        if board[i] == " ":
            board[i] = "X"
            move_val = alpha_beta(board, 0, -math.inf, math.inf, False)
            board[i] = " "
            if move_val > best_val:
                best_val = move_val
                move = i
    return move


# Game loop
def play_game():
    board = [" "] * 9
    human = "O"
    ai = "X"

    print("Tic-Tac-Toe! You are O, AI is X")
    print_board(board)

    while True:
        # Human move
        move = int(input("Enter your move (0-8): "))
        if board[move] != " ":
            print("Invalid move. Try again.")
            continue
        board[move] = human
        print_board(board)

        if check_winner(board):
            print("Winner:", check_winner(board))
            break

        # AI move
        ai_move = best_move(board)
        board[ai_move] = ai
        print("AI plays:")
        print_board(board)

        if check_winner(board):
            print("Winner:", check_winner(board))
            break


if __name__ == "__main__":
    play_game()

# alpha-maximize , beta - minimize

'''
Tic-Tac-Toe! You are O, AI is X
 | | 
 | | 
 | | 

Enter your move (0-8): 5
 | | 
 | |O
 | | 

AI plays:
 | |X
 | |O
 | | 

Enter your move (0-8): 4
 | |X
 |O|O
 | | 

AI plays:
 | |X
X|O|O
 | | 

Enter your move (0-8): 6
 | |X
X|O|O
O| | 

AI plays:
X| |X
X|O|O
O| | 

Enter your move (0-8): 7
X| |X
X|O|O
O|O| 

AI plays:
X|X|X
X|O|O
O|O| 

Winner: X
'''