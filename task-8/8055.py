from itertools import product
cnt = 0
for i in product(sorted("АПРЕЛЬ"),repeat = 6):
    s = "".join(i)
    cnt+=1
    if cnt % 2 !=0 and s[0] not in "АЛ" and s.count("П")>= 2:
        print(cnt)
        break










