import random
import os.path
import json
random.seed()

def draw_board(board):
    # develop code to draw the board
    print()
    print(" --------- ")
    print(" " + board[0][0] + " | " + board[0][1] + " | " + board[0][2] + " ")
    print(" --------- ")
    print(" " + board[1][0] + " | " + board[1][1] + " | " + board[1][2] + " ")
    print(" --------- ")
    print(" " + board[2][0] + " | " + board[2][1] + " | " + board[2][2] + " ")
    print()

def welcome(board):
    # prints the welcome message
    # display the board by calling draw_board(board)
    print('Welcome to the "Unbeatable Noughts and Crosses" game.')
    print("The board positions are shown below:")
    draw_board(board)

def initialise_board(board):
    # develop code to set all elements of the board to one space ' '
    for row in range(3):
        for col in range(3):
            board[row][col] = ' '
    return board

def get_player_move(board):
    # develop code to ask the user for the cell to put the X in,
    # and return row and col
    while True:
        print(" 1 2 3")
        print(" 4 5 6")
        print(" 7 8 9")
        move = input("Choose your square:  ").strip()

        if not move.isdigit():
            print("Invalid input. Please enter a number between 1 and 9.")
            continue

        move_num = int(move)
        if move_num < 1 or move_num > 9:
            print("Invalid input. Please enter a number between 1 and 9.")
            continue

        row = (move_num - 1) // 3
        col = (move_num - 1) % 3

        if board[row][col] != ' ':
            print("That square is already taken. Please choose another.")
            continue

        return row, col

def choose_computer_move(board):
    # develop code to let the computer chose a cell to put a nought in
    # and return row and col
    empty_cells = []
    for row in range(3):
        for col in range(3):
            if board[row][col] == ' ':
                empty_cells.append((row, col))

    # try to win
    for row, col in empty_cells:
        board[row][col] = 'O'
        if check_for_win(board, 'O'):
            board[row][col] = ' '
            return row, col
        board[row][col] = ' '

    # block player win
    for row, col in empty_cells:
        board[row][col] = 'X'
        if check_for_win(board, 'X'):
            board[row][col] = ' '
            return row, col
        board[row][col] = ' '

    # take centre
    if (1, 1) in empty_cells:
        return 1, 1

    # take corner
    corners = [(0,0), (0,2), (2,0), (2,2)]
    free_corners = []
    for c in corners:
        if c in empty_cells:
            free_corners.append(c)
    if free_corners:
        return random.choice(free_corners)

    # random move
    if empty_cells:
        return random.choice(empty_cells)

    return 0, 0

def check_for_win(board, mark):
    # develop code to check if either the player or the computer has won
    # return True if someone won, False otherwise
    for row in range(3):
        if board[row][0] == mark and board[row][1] == mark and board[row][2] == mark:
            return True

    for col in range(3):
        if board[0][col] == mark and board[1][col] == mark and board[2][col] == mark:
            return True

    if board[0][0] == mark and board[1][1] == mark and board[2][2] == mark:
        return True

    if board[0][2] == mark and board[1][1] == mark and board[2][0] == mark:
        return True

    return False

def check_for_draw(board):
    # develop cope to check if all cells are occupied
    # return True if it is, False otherwise
    for row in range(3):
        for col in range(3):
            if board[row][col] == ' ':
                return False
    return True

def play_game(board):
    # develop code to play the game
    initialise_board(board)
    draw_board(board)

    while True:
        row, col = get_player_move(board)
        board[row][col] = 'X'
        draw_board(board)

        if check_for_win(board, 'X'):
            print("You win!")
            return 1

        if check_for_draw(board):
            print("It's a draw!")
            return 0

        row, col = choose_computer_move(board)
        board[row][col] = 'O'
        draw_board(board)

        if check_for_win(board, 'O'):
            print("Computer wins!")
            return -1

        if check_for_draw(board):
            print("It's a draw!")
            return 0

def menu():
    # get user input of either '1', '2', '3' or 'q'
    while True:
        print("1 - Play the game")
        print("2 - Save score in file 'leaderboard.txt'")
        print("3 - Load and display the scores from the 'leaderboard.txt'")
        print("q - End the program")

        choice = input("Enter your choice: ").strip().lower()
        if choice in ('1','2','3','q'):
            return choice
        print("Invalid choice. Please enter 1, 2, 3 or q.")

def load_scores():
    # develop code to load the leaderboard scores
    leaders = {}
    if not os.path.exists('leaderboard.txt'):
        return leaders

    try:
        with open('leaderboard.txt', 'r', encoding='utf-8') as file:
            content = file.read().strip()
            if content:
                leaders = json.loads(content)
    except:
        leaders = {}

    return leaders

def save_score(score):
    # develop code to ask the player for their name
    name = input("Enter your name: ").strip()
    if not name:
        name = "Player"

    leaders = load_scores()
    leaders[name] = score

    with open('leaderboard.txt', 'w', encoding='utf-8') as file:
        json.dump(leaders, file)

def display_leaderboard(leaders):
    # develop code to display the leaderboard scores
    print()
    print("Leaderboard")
    print("-----------")

    if not leaders:
        print("No scores saved yet.")
        return

    sorted_items = sorted(leaders.items(), key=lambda item: item[1], reverse=True)
    for name, score in sorted_items:
        print(name + ": " + str(score))
