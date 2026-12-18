from string import printable as alph
def conv(num,sys):
    res = ""
    while num:
        res = res + alph[num%sys]
        num = num//sys
    return res[::-1] if res else "0"






r = 10
print(conv(r,2))
print(bin(r)[2:])


