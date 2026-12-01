from itertools import product
num = 0
for i in product(sorted("АКЛМНЯ"),repeat = 5):
    s = "".join(i)
    num+=1
    if s[0] == "К" and s[1] == "М":
        print(num)













