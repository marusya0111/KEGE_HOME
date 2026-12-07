from itertools import *
k = 0
for i in set(permutations("СОРТИРОВКА")):
    s = "".join(i)
    for i in "СРТВК":
        s = s.replace(i,"!")
    for i in "ОАИ":
        s = s.replace(i,"*")
    if "!!!" not in s and "***" not in s:
        k +=1
print(k)













