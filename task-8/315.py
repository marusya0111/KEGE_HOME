from itertools import product
k =0
for i in product(sorted("АКЦЕНТ"),repeat = 5):
    s = "".join(i)
    k +=1
    if k % 2 == 0 and s[0] not in "АЕК" and s.count("Т") >= 1:
        print(k)











