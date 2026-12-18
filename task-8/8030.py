from itertools import product
k = 0
from string import printable as alph
for i in product(alph[:14],repeat = 5):
    s ="".join(i)
    if s[0] != "0" and s.count("9") == 1:
        for i in alph[11:14:1]:
            s = s.replace(i,"*")
        if s.count("*") <= 3:
            k+=1
print(k)





