from itertools import product
k = 0
for i in product(sorted("0123456"),repeat = 5):
    s = "".join(i)
    if s[0] != "0" and s.count("0") == 1 and s.count("1") <=2:
        k+=1
print(k)