n = int(input())
heights = list(map(int, input().split()))

max_view = 0
for i in range(n):
    view = 0
    h = heights[i]

    min_gradient = 1e10
    for j in range(i - 1, -1, -1):
        gradient = (h - heights[j]) / (i - j)
        if min_gradient > gradient:
            view += 1
            min_gradient = gradient

    max_gradient = -1e10
    for j in range(i + 1, n):
        gradient = (heights[j] - h) / (j - i)
        if max_gradient < gradient:
            view += 1
            max_gradient = gradient

    max_view = max(max_view, view)

print(max_view)