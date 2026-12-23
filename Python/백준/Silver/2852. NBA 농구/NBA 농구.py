def time_str_to_int(time_str = '48:00'):
    m, s = map(int, time_str.split(':'))
    return m * 60 + s


def time_int_to_str(time):
    return f'{time // 60:02}:{time % 60:02}'


n = int(input())

ans = [0, 0]        # 팀별 이긴 시간
scores = [0, 0]     # 팀별 점수
last_time = 0       # 마지막 확인 시간

for _ in range(n):
    team_str, time_str = input().split()
    team = int(team_str) - 1            # 팀 번호(인덱스)
    time = time_str_to_int(time_str)    # 시간(s)

    # 동점 -> 역전: last_time 갱신 
    if scores[0] == scores[1]:
        last_time = time

    # 동점: 시간 기록
    scores[team] += 1
    if scores[0] == scores[1]:
        ans[not(team)] += time - last_time
        last_time = time
else:
    if scores[0] > scores[1]:
        ans[0] += time_str_to_int() - last_time
    if scores[1] > scores[0]:
        ans[1] += time_str_to_int() - last_time

for s in ans:
    print(time_int_to_str(s))