n = int(input())
heights = list(map(int, input().split()))

views = [0] * n
for i in range(n):
    h = heights[i]

    min_gradient = 1e10
    for j in range(i - 1, -1, -1):
        gradient = (h - heights[j]) / (i - j)
        if min_gradient > gradient:
            views[i] += 1
            min_gradient = gradient

    max_gradient = -1e10
    for j in range(i + 1, n):
        gradient = (heights[j] - h) / (j - i)
        if max_gradient < gradient:
            views[i] += 1
            max_gradient = gradient

print(max(views))