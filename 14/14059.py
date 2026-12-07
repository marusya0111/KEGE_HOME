# a = 0
# for x in range(1,2031):
#     num = 7**170 +7**100 - x
#     xero = 0
#     while num:
#         if num % 7 == 0:
#             xero +=1
#         num=num//7
#     if xero == 70:
#         a = x
# print(a)

from string import printable  as alph
from itertools import product
cnt = 0
for i in product(alph[:15], repeat=5):
    val = "".join(i)
    if val[0] != "0" and val.count("8") == 1:
        for i in alph[10:15]:
            val = val.replace(i,"*")
        if val.count("*") >= 2:
            cnt += 1
print(cnt)









