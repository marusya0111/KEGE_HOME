from string import printable as alph
from itertools import product
k =0
for i in product(alph[:7],repeat = 5):
    s = "".join(i)
    if s[0] != "0" and "00" not in s and "11" not in s and "22" not in s and "33" not in s and "44" not in s and "55" not in s and  "66" not in s and s.count("6") == 1:
        k+=1
print(k)










