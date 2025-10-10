def fast_n_queens(n):
    def solve(row, columns, d1, d2):
        if row == n:
            return 1

        count = 0
        available = ((1 << n) - 1) & ~(columns | d1 | d2)

        while available:
            position = available & -available
            available -= position

            count += solve(
                row + 1, columns | position, (d1 | position) << 1, (d2 | position) >> 1
            )

        return count

    return solve(0, 0, 0, 0)


n = int(input("введите количество ферзей N: "))
result = fast_n_queens(n)
print(f"количество корректных расстановок {n} ферзей: {result}")
