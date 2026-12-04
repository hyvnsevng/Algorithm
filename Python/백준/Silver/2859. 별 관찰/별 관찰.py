def ct(s):
    h, m = map(int, s.split(':'))
    return h * 60 + m

t1, t2, p1, p2 = [ct(input()) for _ in range(4)]
if t1 > t2:
    t1, t2, p1, p2 = t2, t1, p2, p1

days = ["Saturday", "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]

for _ in range(1439*1439):
    if t1 == t2:
        print(days[t1 // 1440 % 7])
        print(f'{t1 % 1440 // 60:02d}:{t1 % 60:02d}')
        break
    if t1 > t2:
        t2 += p2
    else:
        t1 += p1
else:
    print("Never")

