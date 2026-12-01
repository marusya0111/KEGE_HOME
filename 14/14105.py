num = 5**2022 - 2*5**1010 + 25**850 + 2500
cnt = 0
a = []
while num:
    if num%5 == 4:
        cnt+=1
    num = num//5
print(cnt)












