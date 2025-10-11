import itertools

def is_valid_board(board):
    n = len(board)
    for i in range(n):
        for j in range(i + 1, n):
            if abs(i - j) == abs(board[i] - board[j]):
                return False
    return True


def brute_force_n_queens(n):
    count = 0
    for permutation in itertools.permutations(range(n)):
        if is_valid_board(permutation):
            count += 1
    return count


n = int(input("введите количество ферзей N от 1 до 10: "))

if n < 1 or n > 10:
    print(f"N={n} не подходит для переборного метода.")
else:
    result = brute_force_n_queens(n)
    print(f"количество корректных расстановок {n} ферзей: {result}")
