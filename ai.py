import copy
import random


def get(board_size, board_state, row, col):
    if (row < 0 or col < 0 or row >= board_size or col >= board_size):
        return 0
    return board_state[row][col]


# top left, top right, bottom left, bottom right
# top, left, bottom, right
# corners: [#, #, #, #]
# 1 if mine, -1 if enemy, 0 else
# edges: [(#, #), (#, #), (#, #), (#, #)]
# mine first, enemy 2nd, counts
def get_valuables(board_size, board_state, turn):
    enemy = -turn
    corners = [0, 0, 0, 0]
    for i in range(4):
        row = (i // 2) * (board_size - 1)
        col = (i % 2) * (board_size - 1)
        if (board_state[row][col] == turn):
            corners[i] = 1
        elif (board_state[row][col] == enemy):
            corners[i] = -1

    edges = []
    for i in range(4):
        mc = 0
        ec = 0
        if (i % 2):
            col = (i // 2) * (board_size - 1)
            for row in range(1, board_size - 1):
                if (board_state[row][col] == turn):
                    mc += 1
                elif (board_state[row][col] == enemy):
                    ec += 1
        else:
            row = (i // 2) * (board_size - 1)
            for col in range(1, board_size - 1):
                if (board_state[row][col] == turn):
                    mc += 1
                elif (board_state[row][col] == enemy):
                    ec += 1
        edges.append((mc, ec))

    return (corners, edges)


def get_moves(board_size, board_state, turn):
    enemy = -turn
    check_dirs = [(-1, -1), (0, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (0, 1), (1, 1)]
    moves = {}
    for row in range(board_size):
        for col in range(board_size):
            if (board_state[row][col] == 0):
                captures = []
                for dr, dc in check_dirs:
                    temp_caps = []
                    r = row + dr
                    c = col + dc
                    while (True):
                        b = get(board_size, board_state, r, c)
                        if (b == 0):
                            temp_caps = []
                            break
                        elif (b == turn):
                            break
                        temp_caps.append((r, c))
                        r += dr
                        c += dc
                    captures = captures + temp_caps
                if (len(captures)):
                    captures.insert(0, (row, col))
                    moves[(row, col)] = captures
    return moves


def play_move(board_size, board_state, move, turn):
    new_state = copy.deepcopy(board_state)
    for row, col in move:
        new_state[row][col] = turn
    return new_state

def print_board(board_size, board_state, moves, turn):
    print("  \033[4m",end='')
    for col in range(board_size):
        print(col, end="\033[0m \033[4m")
    print("\033[0m")
    
    for row in range(board_size):
        print(row, end='|')
        
        for col in range(board_size):
                
            if ((row, col) in moves):
                print("\033[1;37m", end='')
                print("+", end=' ')
            else:
                if (board_state[row][col] == 1):
                    print("\033[1;36mW", end=' ')
                elif (board_state[row][col] == -1):
                    print("\033[1;31mB", end=' ')
                else:
                    print("\033[0;30mO", end=' ')
        print("\033[0m")

    print("Turn: ", end='')
    if (turn == 1):
        print("\033[1;36m@\033[0m")
    else:
        print("\033[1;31m@\033[0m")

        
def print_board_caps(board_size, board_state, move, turn):
    turnstr = 'W' if turn == 1 else 'B'
    print("  \033[4m",end='')
    for col in range(board_size):
        print(col, end="\033[0m \033[4m")
    print("\033[0m")
    
    for row in range(board_size):
        print(row, end='|')
        
        for col in range(board_size):
                
            if ((row, col) in move):
                if ((row, col) == move[0]):
                    print("\033[4m", end='')
                print("\033[1;33m", end='')
                print(turnstr, end='')
                print("\033[0m", end=' ')
            else:
                if (board_state[row][col] == 1):
                    print("\033[1;36mW", end=' ')
                elif (board_state[row][col] == -1):
                    print("\033[1;31mB", end=' ')
                else:
                    print("\033[0;30mO", end=' ')
        print("\033[0m")


# assuming size is at least 6, pretend size is 6 basically

# 00 10 20 30 40 50 60 70 -> 00 10 20
# 01 11 21 31 41 51 61 71       11 21
# 02 12 22 32 42 52 62 72          22
# 03 13 23 33 43 53 63 73
# 04 14 24 34 44 54 64 74
# 05 15 25 35 45 55 65 75
# 06 16 26 36 46 56 66 76
# 07 17 27 37 47 57 67 77
def get_mirrored(board_size, row, col):
    quad = 0
    if (row >= board_size // 2):
        row = board_size - 1 - row
        quad += 2
    if (col >= board_size // 2):
        col = board_size - 1 - col
        quad += 1
    if (row > col):
        row, col = col, row
    if (col > 2):
        col = 2
        if (row > 2):
            row = 2

    return (row, col, quad)


def count_pieces(board_size, board_state, turn):
    mc = 0
    ec = 0
    enemy = -turn
    for row in range(board_size):
        for col in range(board_size):
            if (board_state[row][col] == turn):
                mc += 1
            elif (board_state[row][col] == enemy):
                ec += 1
    return (mc, ec)

def makeints(board_size, board_state):
    pieces = {'W': 1, 'B': -1, ' ': 0}
    board = []
    for row in range(board_size):
        board.append([])
        for col in range(board_size):
            board[row].append(pieces[board_state[row][col]])
    return board

def makestrings(board_size, board_state):
    pieces = {1: 'W', -1: 'B', 0: ' '}
    board = []
    for row in range(board_size):
        board.append([])
        for col in range(board_size):
            board[row].append(pieces[board_state[row][col]])
    return board


def get_move_rec(board_size, board_state, turn, depth, stuck, minmax, lookcount):    
    enemy = -turn
    original = turn if depth % 2 == 0 else enemy
    lookcount[0] += 1
    
    mcount, ecount = count_pieces(board_size, board_state, original)
    turncount = mcount + ecount - 4
    corners, edges = get_valuables(board_size, board_state, original)
    score = mcount - ecount
    for c in corners:
        score += 1000 * c
    for me, ee in edges:
        score += 20 * (me - ee)
        
    moves = get_moves(board_size, board_state, turn)
    
    
    if (len(moves) == 0):
        if (stuck):
            if (mcount > ecount):
                return (-1, -1, 10000000)
            elif (mcount < ecount):
                return (-1, -1, -10000000)
            else: # not as bad to tie, will pick this over losing
                return (-1, -1, -500000)
        else:
            mr, mc, ms = get_move_rec(board_size, board_state, enemy, depth + 1, True, None, lookcount)
            return (-1, -1, ms)

    edges_m = []
    corners_m = []
    tcorners_m = []
    tedges_m = []
    centers_m = []
    weights = [[10.0, 0.7, 1.2],
               [ 0.0, 0.7, 0.9],
               [ 0.0, 0.0, 1.0]]
    for m in moves:
        r, c = m
        mr, mc, quad = get_mirrored(board_size, r, c)
        w = weights[mr][mc]
        move = (m, w)
        if (mc == 0):
            corners_m.append(move)
        elif (mc == 1):
            if (corners[quad] == 1 and turn == original):
                edges_m.append((m, weights[0][2]))
            else:
                tcorners_m.append(move)
        elif (mr == 0):
            edges_m.append(move)
        elif (mr == 1):
            tedges_m.append(move)
        else:
            centers_m.append(move)

    if (len(corners_m)):
        maxcap = 0
        maxindex = None
        for m, w in corners_m:
            if (len(moves[m]) > maxcap):
                maxcap = len(moves[m])
                maxindex = m
        r, c = m
        if (original == turn):
            return (r, c, 5000)
        else:
            return (r, c, -5000)

    moveslist = edges_m + centers_m + tedges_m + tcorners_m
        
    if (depth > 7 and (board_size * board_size - ecount - mcount) > 20):
        return (-1, -1, score)
    if (lookcount[0] > 20000):
        return (-1, -1, score)
    
    minmaxval = None
    ret = None
    for m, w in moveslist:
        state = play_move(board_size, board_state, moves[m], turn)
        mr, mc, score = get_move_rec(board_size, state, enemy, depth + 1, False, minmaxval, lookcount)
        mr, mc = m
        score *= w
        if (original == turn): # max, parent is min
            if (minmaxval == None or score > minmaxval):
                minmaxval = score
                ret = (mr, mc, score)
            if (minmax):
                if (minmaxval > minmax):
                    break
        else: # min, parent is max
            if (minmaxval == None or score < minmaxval):
                minmaxval = score
                ret = (mr, mc, score)
            if (minmax):
                if (minmaxval < minmax):
                    break
    return ret

    

# board_size: int
# board_state: 2d array of 'W', 'B', ' '
# turn: 'W' or 'B'
# time_left: int
# opponent_time_left: int
# return: [row, col] or None
def get_move(board_size, board_state, turn, time_left, opponent_time_left):
    boardint = makeints(board_size, board_state)
    turnint = 1 if turn == 'W' else -1
    
    '''if (turn == 'W'):
        moves = get_moves(board_size, boardint, turnint)
        if (len(moves) == 0):
            return None
        index = random.randint(0, len(moves) - 1)
        count = 0
        for m in moves:
            if (count == index):
                r, c = m
                return [r, c]
            count += 1
    else:'''
    lookcount = [0]
    row, col, score = get_move_rec(board_size, boardint, turnint, 0, False, None, lookcount)
    mc, ec = count_pieces(board_size, boardint, turnint)
    turncount = board_size * board_size - mc - ec
    print(turncount, end=' ')
    print(lookcount[0])
    if (row == -1 and col == -1):
        return None
    return [row, col]


random.seed(0)

board_state = [
    [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' '],
    [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' '],
    [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' '],
    [' ', ' ', ' ', 'B', 'W', ' ', ' ', ' '],
    [' ', ' ', ' ', 'W', 'B', ' ', ' ', ' '],
    [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' '],
    [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' '],
    [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ']
]
board_size = 8
turn = 'B'
notturn = 'B'
if (turn == 'B'):
    notturn = 'W'
turnint = -1
notturnint = -turnint
autoplay = True

passlast = False
while (True):
    rc = get_move(board_size, board_state, turn, 0, 0)
    boardint = makeints(board_size, board_state)
    moves = get_moves(board_size, boardint, turnint)
    #if (not autoplay):
    print_board(board_size, boardint, moves, turnint)
    print(rc)
        
    if (len(moves)):
        passlast = False
        if (not autoplay):
            while (True):
                inp = input("row col: ")
                if (inp == ""):
                    row = rc[0]
                    col = rc[1]
                else:
                    inp = inp.split(' ')
                    row = int(inp[0])
                    col = int(inp[1])
                if ((row, col) in moves):
                    break
                print("Invalid Move")
        else:
            row = rc[0]
            col = rc[1]

        #if (not autoplay):
        print_board_caps(board_size, boardint, moves[(row, col)], turnint)
        board_state = play_move(board_size, boardint, moves[(row, col)], turnint)
        board_state = makestrings(board_size, board_state)
    else:
        if (passlast):
            print("Game Over")
            bcount, wcount = count_pieces(board_size, boardint, -1)
            print("\033[1;36mW:", end='')
            print(wcount, end='')
            print("\033[0m - \033[1;31mB:", end='')
            print(bcount, end='')
            print("\033[0m")
            
            if (wcount > bcount):
                print("\033[1;36mWhite Wins!\033[0m")
            elif (bcount > wcount):
                print("\033[1;31mBlack Wins!\033[0m")
            else:
                print("Tie")
            break
        passlast = True
        print("Pass")

    turn, notturn = notturn, turn
    turnint, notturnint = notturnint, turnint
