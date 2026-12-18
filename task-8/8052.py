from itertools import product
k =0
for i in product(sorted("АКЦЕНТ"),repeat = 5):
    s ="".join(i)
    k +=1
    if k % 2 == 0 and s[0] != "А" and s[0] != "Е" and s[0] != "К" and s.count("Ц") >= 2:
        print(k)
        break











