def solve():
    n, m = map(int, input().split())

    rect = [input() for _ in range(n)]

    x = min(n, m)
    for l in range(x - 1, 0, -1):
        for r in range(0, n - l):
            for c in range(0, m - l):
                if rect[r][c] == rect[r][c + l] == rect[r + l][c] == rect[r + l][c + l]:
                    return (l + 1) ** 2
    
    return 1

print(solve())
