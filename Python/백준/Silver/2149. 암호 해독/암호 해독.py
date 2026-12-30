key = input()
word = input()

n = len(key)

indices = [0] * n

for i, v in enumerate(sorted(range(n), key=lambda x: key[x])):
    indices[v] = i

m = len(word)
k = m // n
ans = ''
for i in range(m):
    row, col = i // n, i % n
    ans += word[indices[col] * k + row]
print(ans)
