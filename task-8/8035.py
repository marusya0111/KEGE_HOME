from string import printable as alph
from itertools import product
k =0
for i in product(alph[:9],repeat = 5):
    s = "".join(i)
    if s[0] != "0" and s.count("0") == 1:
        for i in alph[1:8:2]:
            s = s.replace(i,"!")
        if "!0" not in s and "0!" not in s:
            k +=1
print(k)