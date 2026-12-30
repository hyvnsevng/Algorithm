def quick_sort(A, p, r):
    stack = [(p, r)]
    while stack:
        i, j = stack.pop()
        if i >= j:
            continue
        q = partition(A, i, j)
        stack.append((q + 1, j))
        stack.append((i, q - 1))


def partition(A, p, r):
    global K

    x = A[r]        # 피벗
    q = rank[x]     # 피벗이 이동할 자리
    count = q - p + (q != r)    # 이번 파티션 교환 횟수
    # p~r에서 피벗(A[r])보다 작은 애들은 앞으로
    # 그럼 q 왼쪽은 전부 q보다 작은, q 오른쪽은 전부 q보다 큰 애들
    # 피벗이 최대값인 경우 -> 제자리 교환만 발생
    if q == r:
        if K <= count:
            v = A[p + K - 1]
            print(v, v)
            exit()
        K -= count
        return q

    i = p - 1

    # 이번 파티션에서 안 끝남
    if K > count:
        K -= count
        for j in range(p, r):
            if A[j] <= x:
                i += 1
                if i != j:
                    A[i], A[j] = A[j], A[i]
        
        A[q], A[r] = A[r], A[q]
        return q
        
    # 이번 파티션에서 끝나는 경우
    for j in range(p, r):
        if A[j] <= x:
            i += 1
            A[i], A[j] = A[j], A[i]
            K -= 1
            if K == 0:
                print(A[i], A[j])
                exit()
    print(A[r], A[q])
    exit()


N, K = map(int, input().split())
A = list(map(int, input().split()))
rank = {v: i for i, v in enumerate(sorted(A))}

quick_sort(A, 0, N - 1)
print(-1)