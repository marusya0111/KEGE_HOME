a = []
for N in range(1,1000):
    R = bin(N)[2:]
    if N %2 == 0:
        R = R + "0"
    else:
        R = R + "1"
    if R.count("1") % 3 ==0:
        R = "11" + R[2:]
    else:
        R = "10"+ R[2:]
    R = int(R,2)
    if R >=26:
        a.append(N)
print(min(a))


# r = "12345"
# print(r[2:])
