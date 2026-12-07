from itertools import *
k = 0
from string import printable as alph
for i in product(alph[:2],repeat = 16):
    s = "".join(i)
    if s[0] != "0" and s.count("1") % 3 == 0:
        k+=1
print(k)














