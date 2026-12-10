l, r = input().split()

ans = 0
if len(l) == len(r):
    for a, b in zip(l, r):
        if a != b:
            break
        if a == '8':
            ans += 1

print(ans)
