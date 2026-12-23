from collections import deque

n, l = map(int, input().split())
arr = list(map(int, input().split()))

ans = [0] * n
dq = deque()    # 값 기준 오름차순 덱: (인덱스, 값)
for i in range(n):
    x = arr[i]

    # 범위 내 오름차순 정렬 -> 앞 순서의 큰 값은 제거
    # x가 범위 내에 남아있으면 x보다 큰 값은 어차피 못 씀
    while dq and dq[-1][1] >= x:
        dq.pop()

    # 덱 길이 유지
    dq.append((i, x))
    if dq and dq[0][0] < i - l + 1:
        dq.popleft()
    
    # 범위 내 최소값 저장
    ans[i] = dq[0][1]

print(*ans)
