from random import randrange

def display_board(board):
    ''' Objective: Display the current state of the board in the console.

        Args: board: current state of game board, list type. It's a 3x3 matrix.

        Returns: None (it's a visual print of the board).
    '''
    print("+-------" * 3,"+", sep="")
    for row in range(3):
        print("|       " * 3,"|", sep="")
        for col in range(3):
            print("|   " + str(board[row][col]) + "   ", end="")
        print("|")
        print("|       " * 3,"|",sep="")
        print("+-------" * 3,"+",sep="")

def draw_move(board):
    ''' Objective: Accept the current status of the board and randomly chooses a place to put machine movement X.

        Creates a list of empty squares. If the list isn't empty machine makes its random movement

        Args:   board (list): Current state of the game board.

        Returns: None (the list is modified here)
    '''
    free_moves = make_list_of_free_fields(board) 
    counter = len(free_moves)
    if counter > 0:	
        this = randrange(counter)
        row, col = free_moves[this]
        board[row][col] = 'X'

def enter_move(board):
    ''' Objective: Accept the current statatus of the board, ask the user for a move and add it if it's valid.
        Note: User always uses O in this code, and machine always uses X. <- This is a future change I want to make 
                                                                             but currently is a project requirement.

        Checks if the value is between 1 and 9 and if the chosen square is free. If valid, updates the board with O

        Args:   board (list): Current state of the game board.
                move (it's the user input of a number)

        Returns: None (the list is modified here)
    '''
    movement_ok = False
    
    while not movement_ok:
        move = input("Your turn! Enter a number between 1 and 9: ") 

        if len(move) == 1 and move >= '1' and move <= '9': #User movement validation
            move = int(move) - 1 	                   #Converts 1-9 movement to 0-8 matrix index
            row = move // 3 	
            col = move % 3
            free_moves=make_list_of_free_fields(board) 
            if (row, col) in free_moves:                   #Check if the square is actually free
                board[row][col] = 'O' 
                movement_ok = True                         #Finish the loop with a valid move
            else:
                print("That square is occupied! Try again.")
        else:
            print("Bad input! Enter a number between 1 and 9.")
	
def make_list_of_free_fields(board):
    ''' Objective: scan the board and build a list of every empty square.
        Iterate through the 3x3 matrix. If a cell doesn't contain a movement (O or X) it's considered free.

        Args: board: current state of game board, list type. It's a 3x3 matrix

        Returns: free_squares: A list of tuples (row, col) for empty squares.
    '''
    free_squares = []	
    for row in range(3): 
        for col in range(3): 
            if board[row][col] not in ['O','X']: 
                free_squares.append((row,col)) 
    return free_squares


def victory_for(board, sign):
    ''' Objective: establish the win conditions for the game and return who won.

        Choses who is looking for to win X to O and correlates them to 'Machine' and 'User' respectively
        If some win condition is met returns who won.

        Args: board: current state of game board, list type. It's a 3x3 matrix
                sign: the player's symbol in the game. X or O. String type

        Returns: winner_name: String that addresses who won. 'Machine' or 'User' if there's a winner. Otherwise None.
    '''
    
    if sign == "X":	
        winner_name = 'Machine'	
    elif sign == "O": 
        winner_name = 'User'	#In the future I'd like to allow the user to write their own name.
    else:
        winner_name = None	
    for i in range(3):
        if board[i][0] == sign and board[i][1] == sign and board[i][2] == sign:#row win condition check
            return winner_name
        if board[0][i] == sign and board[1][i] == sign and board[2][i] == sign:#column win condition check
            return winner_name
    if board[0][0] == sign and board[1][1] == sign and board[2][2] == sign:#Main diagonal win condition check
        return winner_name                                          
    if board[0][2] == sign and board[1][1] == sign and board[2][0] == sign:#Crossed diagonal win condition check
        return winner_name                 

    return None
'''
+===========================================+
|         MAIN EXECUTION BLOCK              |
+===========================================+

Ensures the game runs only if executed directly, not if imported as a module in another project
'''
if __name__== "__main__":

    '''Game start: Creates the board and defines the initial conditions.'''
    board = [[1,2,3],
             [4,'X',6],
             [7,8,9]]             #Starting board, with machine's first move in the center

    free_squares = make_list_of_free_fields(board)
    user_turn = True
    victor=None

    print("Welcome to Tic-Tac-Toe!")
    print("You play as 'O'. Machine plays as 'X'. Good luck!")

    '''Game loop: Runs as long as there's empty squares on the board or someone wins.'''
    while len(free_squares)>0:
        display_board(board)

        if user_turn:
            enter_move(board)
            victor = victory_for(board,'O')
        else:	
            draw_move(board)
            victor = victory_for(board,'X')
        
        if victor != None:          #Check if someone won to stop the game immediately
            break
        
        user_turn = not user_turn   #Switch turns and update the list of free squares	
        free_squares = make_list_of_free_fields(board)

    '''Game end: Finishes and prints the winner'''
    display_board(board)
    if victor == 'User':
        print("You won! Congratulations!")
    elif victor == 'Machine':
        print("Game over. Machine won!")
    else:
        print("It's a tie! Let's play again")
