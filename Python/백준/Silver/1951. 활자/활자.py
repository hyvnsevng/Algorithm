n = int(input())
s = 9
k = 1
ans = 0
while True:
    if n < s:
        ans = (ans + n * k) % 1234567
        break
    
    ans = (ans + s * k) % 1234567
    n -= s
    k += 1
    s *= 10

print(ans)