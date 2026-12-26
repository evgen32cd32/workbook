def up_pipe(board, k):
    return k-1j in board and (board[k-1j] == '|' or board[k-1j] == 'F' or board[k-1j] == '7')

def up_wall(board, k):
    return k-1j not in board or board[k-1j] == '#' or board[k-1j] == '-' or board[k-1j] == 'L' or board[k-1j] == 'J'

def down_pipe(board, k):
    return k+1j in board and (board[k+1j] == '|' or board[k+1j] == 'L' or board[k+1j] == 'J')

def down_wall(board, k):
    return k+1j not in board or board[k+1j] == '#' or board[k+1j] == '-' or board[k+1j] == 'F' or board[k+1j] == '7'

def left_pipe(board, k):
    return k-1 in board and (board[k-1] == '-' or board[k-1] == 'F' or board[k-1] == 'L')

def left_wall(board, k):
    return k-1 not in board or board[k-1] == '#' or board[k-1] == '|' or board[k-1] == '7' or board[k-1] == 'J'

def right_pipe(board, k):
    return k+1 in board and (board[k+1] == '-' or board[k+1] == '7' or board[k+1] == 'J')

def right_wall(board, k):
    return k+1 not in board or board[k+1] == '#' or board[k+1] == '|' or board[k+1] == 'F' or board[k+1] == 'L'

cost = {
    '|' : 2,
    '-' : 3,
    'F' : 5,
    '7' : 7,
    'L' : 11,
    'J' : 13
}

with open('./data/advent2026/advent_09.txt','r') as f:
    inp_board = {j+1j*i:c for i,line in enumerate(f.readlines()) for j,c in enumerate(line) if c != '\n'}

def rec(board, first = False, lvl = 0):
    damaged = [k for k,v in board.items() if v == '.']
    while True:
        new_damaged = []
        for k in damaged:
            if left_wall(board,k) and right_wall(board,k) or up_pipe(board,k) and down_pipe(board,k):
                if up_wall(board,k) or down_wall(board,k) or left_pipe(board,k) or right_pipe(board,k):
                    return -1
                board[k] = '|'
                continue
            if left_pipe(board,k) and right_pipe(board,k) or up_wall(board,k) and down_wall(board,k):
                if left_wall(board,k) or right_wall(board,k) or up_pipe(board,k) or down_pipe(board,k):
                    return -1
                board[k] = '-'
                continue
            if left_wall(board,k) and up_wall(board,k) or right_pipe(board,k) and down_pipe(board,k):
                if right_wall(board,k) or down_wall(board,k) or left_pipe(board,k) or up_pipe(board,k):
                    return -1
                board[k] = 'F'
                continue
            if right_wall(board,k) and up_wall(board,k) or left_pipe(board,k) and down_pipe(board,k):
                if left_wall(board,k) or down_wall(board,k) or right_pipe(board,k) or up_pipe(board,k):
                    return -1
                board[k] = '7'
                continue
            if left_wall(board,k) and down_wall(board,k) or right_pipe(board,k) and up_pipe(board,k):
                if right_wall(board,k) or up_wall(board,k) or left_pipe(board,k) or down_pipe(board,k):
                    return -1
                board[k] = 'L'
                continue
            if right_wall(board,k) and down_wall(board,k) or left_pipe(board,k) and up_pipe(board,k):
                if left_wall(board,k) or up_wall(board,k) or right_pipe(board,k) or down_pipe(board,k):
                    return -1
                board[k] = 'J'
                continue
            new_damaged.append(k)
        if len(new_damaged) == len(damaged) or len(new_damaged) == 0:
            damaged = new_damaged
            break
        damaged = new_damaged
    pipe = {k for k,v in board.items() if v != '#'}
    while len(pipe) > 0:
        to_visit = [next(iter(pipe))]
        while len(to_visit) > 0:
            k = to_visit.pop()
            pipe.remove(k)
            if len(to_visit) > 0 and k == to_visit[0]:
                if len(damaged) == 0 and len(pipe) == 0:
                    return sum([cost[v] * (1 + int(k.imag) + 1000*int(k.real)) for k,v in board.items() if v in cost])
                return -1
            if k-1j in pipe and up_pipe(board,k):
                to_visit.append(k-1j)
            if k+1j in pipe and down_pipe(board,k):
                to_visit.append(k+1j)
            if k-1 in pipe and left_pipe(board,k):
                to_visit.append(k-1)
            if k+1 in pipe and right_pipe(board,k):
                to_visit.append(k+1)
    if first:
        # first answer
        print(sum([cost[v] * (1 + int(k.imag) + 1000*int(k.real)) for k,v in board.items() if v in cost]))
    for k in damaged:
        pot = {'|','-','F','L','J','7'}
        if up_pipe(board,k):
            pot.intersection_update({'|','L','J'})
        if down_pipe(board,k):
            pot.intersection_update({'|','F','7'})
        if left_pipe(board,k):
            pot.intersection_update({'-','7','J'})
        if right_pipe(board,k):
            pot.intersection_update({'-','L','F'})
        if up_wall(board,k):
            pot.difference_update({'|','L','J'})
        if down_wall(board,k):
            pot.difference_update({'|','F','7'})
        if left_wall(board,k):
            pot.difference_update({'-','7','J'})
        if right_wall(board,k):
            pot.difference_update({'-','L','F'})
        if len(pot) == 2:
            pit = iter(pot)
            res1 = rec({a:next(pit) if a == k else b for a,b in board.items()}, lvl=lvl+1)
            if res1 != -1:
                return res1
            return rec({a:next(pit) if a == k else b for a,b in board.items()}, lvl=lvl+1)

# second answer
print(rec(inp_board, True))