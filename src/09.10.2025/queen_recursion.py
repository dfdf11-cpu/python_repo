def recursive_n_queens(n):
    def is_safe(board, row, col):
        for i in range(row):
            if board[i] == col or abs(board[i] - col) == abs(i - row):
                return False
        return True

    def solve(row, board):
        if row == n:
            return 1
        count = 0
        for col in range(n):
            if is_safe(board, row, col):
                board[row] = col
                count += solve(row + 1, board)
        return count

    return solve(0, [-1] * n)

n = int(input("введите количество ферзей N: "))
result = recursive_n_queens(n)
print(f"количество корректных расстановок {n} ферзей: {result}")
