Y = int(input())

days = [[31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31], [31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]]

d = 0
ans = 0

for y in range(2019, Y + 1):
    leap = False
    if y % 400 == 0 or (y % 100 != 0 and y % 4 == 0):
        leap = True

    for m in range(12):
        if (d + 13) % 7 == 4:
            ans += 1
        d += days[leap][m]

print(ans)
