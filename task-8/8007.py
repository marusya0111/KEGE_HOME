from itertools import product
from string import printable as alph
k = 0
for i in product(alph[:9],repeat=5):
    s = "".join(i)
    if s[0] != "0" and s[0] not in "1357" and s[-1] not in "18" and s.count("3") <= 1:
        k+=1
print(k)