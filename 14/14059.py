a = 0
for x in range(1,2031):
    num = 7**170 +7**100 - x
    xero = 0
    while num:
        if num % 7 == 0:
            xero +=1
        num=num//7
    if xero == 70:
        a = x
print(a)











