a = []
for N in range(1,1000):
    R = bin(N)[2:]
    sumi = R.count("1")
    ost = sumi % 2
    R = R + str(ost)
    sumi1 = R.count("1")
    ost2 = sumi1 % 2
    R = R + str(ost2)
    R = int(R,2)
    if R > 253:
        a.append(N)
print(min(a))








