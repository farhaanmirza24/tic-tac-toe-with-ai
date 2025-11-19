import math



HUMAN = -1
AI = 1

board = [0, 0, 0,
         0, 0, 0,
         0, 0, 0]

def draw_board(current_board):
    """Draws the board with X, O, and cell numbers."""
    chars = {HUMAN: 'X', AI: 'O', 0: ' '}
    print("\n--- Tic-Tac-Toe ---")
    for i in range(3):
        row = [chars[current_board[3*i + j]] for j in range(3)]
        print(f"| {row[0]} | {row[1]} | {row[2]} |   ({3*i + 1}) ({3*i + 2}) ({3*i + 3})")
        if i < 2:
            print("-------------")
    print("-------------------\n")

def check_win(current_board, player):
    """Checks if the given player has won."""
    winning_combinations = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],
        [0, 3, 6], [1, 4, 7], [2, 5, 8],
        [0, 4, 8], [2, 4, 6]
    ]
    
    for combo in winning_combinations:
        if all(current_board[cell] == player for cell in combo):
            return True
    return False

def empty_cells(current_board):
    """Returns a list of all indices (0-8) of empty cells."""
    return [i for i, cell in enumerate(current_board) if cell == 0]

def game_over(current_board):
    """Checks if the game has ended (win or draw)."""
    return check_win(current_board, HUMAN) or check_win(current_board, AI) or len(empty_cells(current_board)) == 0

def set_move(current_board, cell, player):
    """Places the player's marker on the board at the specified cell."""
    if cell in empty_cells(current_board):
        current_board[cell] = player
        return True
    return False


def minimax(current_board, depth, player):
    """
    Minimax function to determine the optimal move.
    
    :param depth: Current depth in the search tree (used for tie-breaking).
    :param player: The current player (AI or HUMAN).
    :return: A list [score, move_index]
    """
    if check_win(current_board, HUMAN):
        return [-10 + depth, -1]
    if check_win(current_board, AI):
        return [10 - depth, -1]
    if len(empty_cells(current_board)) == 0:
        return [0, -1]

    best_move = -1
    
    if player == AI:
        best_score = -math.inf
    else:
        best_score = math.inf

    for cell in empty_cells(current_board):
        current_board[cell] = player
        
        score, _ = minimax(current_board, depth + 1, -player)
        
        current_board[cell] = 0

        if player == AI:
            if score > best_score:
                best_score = score
                best_move = cell
        else:
            if score < best_score:
                best_score = score
                best_move = cell

    return [best_score, best_move]


def ai_turn(current_board):
    """AI uses Minimax to find the best move."""
    if game_over(current_board):
        return
    
    score, move = minimax(current_board, 0, AI)
    
    if move != -1:
        set_move(current_board, move, AI)
        print(f"🤖 AI chose cell {move + 1}")

def human_turn(current_board):
    """Gets the human player's input."""
    valid_move = False
    
    while not valid_move:
        try:
            move = int(input("Your move (1-9): ")) - 1
            
            if 0 <= move <= 8 and move in empty_cells(current_board):
                valid_move = set_move(current_board, move, HUMAN)
            else:
                print("Invalid move. Please choose an empty cell between 1 and 9.")
        except ValueError:
            print("Invalid input. Please enter a number.")
            
def main_game():
    """Main game loop."""
    print("Welcome to Tic-Tac-Toe!")
    print("You are 'X' (1st move), the AI is 'O'.")
    
    current_player = HUMAN

    while not game_over(board):
        draw_board(board)
        
        if current_player == HUMAN:
            human_turn(board)
        else:
            ai_turn(board)
        
        current_player = -current_player
        
    draw_board(board)
    if check_win(board, HUMAN):
        print("🎉 You beat the unbeatable AI! (Highly unlikely!)")
    elif check_win(board, AI):
        print("🤖 AI wins! Better luck next time.")
    else:
        print("🤝 It's a Draw!")

if __name__ == "__main__":
    main_game()