from string import printable
from itertools import *
k = 0
for i in set(permutations(("КИДАЛА"), r= 5)):
    s = "".join(i)
    if  "АА" not in s:
        k +=1
print(k)















