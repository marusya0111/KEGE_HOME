from itertools import *
k =0
for i in set(permutations("ПАРИЖАНКА")):
    s = "".join(i)
    for i in "АИ":
        s = s.replace(i,"!")
    if s.count("!!") == 1 and "!!!" not in s:
        k +=1
print(k)








