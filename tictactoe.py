"""
Tic Tac Toe Player
"""

import math

X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    """
    Returns player who has the next turn on a board.
    """
    x = 0
    o = 0

    for li in board:
        for item in li:
            if item == X:
                x+=1
            elif item == O:
                o+=1

    if x == 0 and o == 0:
        return X
    elif x == o:
        return X
    elif o > x:
        return X
    else:
        return O

    raise NotImplementedError


def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    output = set()

    for i in range(3):
        for j in range(3):
            if bool(board[i][j]) == False:
                output.add((i, j))
    
    return output

    raise NotImplementedError


def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """

    # When action not valid
    if bool(board[action[0]][action[1]]) == True:
        raise E("Action Invalid")

    output = [[EMPTY, EMPTY, EMPTY],[EMPTY, EMPTY, EMPTY],[EMPTY, EMPTY, EMPTY]]
    for i in range(3):
        for j in range(3):
            output[i][j] = board[i][j]
    
    output[action[0]][action[1]] = player(board)

    return output

    raise NotImplementedError


def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    possibilities = []

    # Horizontally
    for i in range(3):
        possibilities.append(board[i].copy())
    # Vertically
    for i in range(3):
        tmp = []
        for j in range(3):
            tmp.append(board[j][i])
        possibilities.append(tmp.copy())
    # Diagonally
    tmp = []
    tmp1 = []
    for i in range(3):
        tmp.append(board[i][i])
        tmp1.append(board[i][2-i])
    possibilities.append(tmp.copy())
    possibilities.append(tmp1.copy())

    for pos in possibilities:
        if pos == ['X', 'X', 'X']:
            return X
        elif pos == ['O', 'O', 'O']:
            return O

    return None

    raise NotImplementedError


def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    if winner(board) is not None:
        return True
    if any((bool(board[i][j]) == False) for i in range(3) for j in range(3)):
        return False
    return True
    raise NotImplementedError


def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    if winner(board) == O:
        return -1
    elif winner(board) == X:
        return 1
    else:
        return 0
        
    raise NotImplementedError


def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """
    if player(board) == X:
        pos, _ = MAX(board)
        return pos
    else:
        pos, _ = MIN(board)
        return pos

    raise NotImplementedError

def MIN(board):
    pos = () # action
    min_util = 1
    for action in actions(board):
        current = result(board, action)
        if terminal(current) == False:
            _, next_util = MAX(current)
        else:
            next_util = utility(current)

        if next_util <= min_util:
            min_util = next_util
            pos = action

        if min_util == -1:
            return (pos, min_util)
    return (pos, min_util)

def MAX(board):
    pos = () # action
    max_util = -1
    for action in actions(board):
        current = result(board, action)
        if terminal(current) == False:
            _, next_util = MIN(current)
        else:
            next_util = utility(current)

        if next_util >= max_util:
            max_util = next_util
            pos = action

        if max_util == 1:
            return (pos, max_util)
    return (pos, max_util)