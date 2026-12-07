from string import printable as alph
from itertools import product
k =0
for i in product(alph[:7],repeat = 5):
    s = "".join(i)
    if s[0] != "0" and s[0] in alph[:8:2] and s[-1] not in "012" and s.count("4") <= 1:
        k+=1
print(k)