def is_safe(board, row, col):
    for i in range(row):
        if board[i] == col or abs(board[i] - col) == abs(i - row):
            return False
    return True

def solve(board, row, n, res):
    if row == n:
        res.append(board[:])
        return

    for col in range(n):
        if is_safe(board, row, col):
            board[row] = col
            solve(board, row + 1, n, res)

def solve_nqueen(n):
    board = [-1] * n
    res = []
    solve(board, 0, n, res)
    return res
