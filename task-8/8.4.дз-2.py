from itertools import *
from string import printable as alph
k = 0
for i in product(alph[:12],repeat = 7) :
    s = "".join(i)
    if s[0]!= "0" and s.count("b") == 2:
        for i in alph[:12:2]:
            s = s.replace(i,"*")
        for i in alph[1:12:2]:
            s = s.replace(i,"!")
        if "**" not in s and "!!" not in s:
            k +=1
print(k)





