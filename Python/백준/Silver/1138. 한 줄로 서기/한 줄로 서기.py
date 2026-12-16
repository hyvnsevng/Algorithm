n = int(input())
orders = list(map(int, input().split()))
ans = [0] * n
for i in range(n):
    o = orders[i]   # 왼쪽에 몇명 있는지

    # 왼쪽에 빈 자리 o개 이후 다음 빈 자리에 세움
    for j in range(n):
        if ans[j] == 0:
            o -= 1
        if o < 0:
            ans[j] = i + 1
            break

print(*ans)
