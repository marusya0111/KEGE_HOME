from string import printable as alph
from itertools import product
k =0
for i in product(alph[:10],repeat = 4):
    s = "".join(i)
    if s[0] != "0" and len(set(s)) == 4:
        for i in alph[:10:2]:
            s = s.replace(i,"*")
        for i in alph[1:10:2]:
            s = s.replace(i,"!")
        if "**" not in s and "!!" not in s:
            k+=1
print(k)