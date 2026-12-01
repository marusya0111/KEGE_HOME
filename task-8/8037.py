from itertools import product
num = 0
for i in product(sorted("ПОБЕДА"),repeat = 6):
    s = "".join(i)
    num+=1
    if s[0] == "О" and len(set(s)) == 6:
        print(num)