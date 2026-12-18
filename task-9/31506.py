f = open("1")
k = 0
for s in f:
    a = [int(x) for x in s.split()]
    a1 = [x for x in a if a.count(x) ==1]
    a1 = sorted(a1)
    if len(a1) == 5 and (max(a1) + min(a1))*2 > sum(a1) - min(a1) - max(a1):
        k +=1
print(k)







