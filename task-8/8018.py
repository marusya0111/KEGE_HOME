from itertools import product
num = 0
for i in product(sorted("АВОРТ"),repeat = 6):
    s ="".join(i)
    num+=1
    if "ВОРОТА" in s:
        print(num)













