# from string import printable as alph
# def conv(num,sys):
#     res = ""
#     while num:
#         res  = res + alph[num % sys]
#         num= num//sys
#     return res[::-1] if res else "0"
# a = []
# for N in [777]:
#     R = conv(N,8)
#     cnt = sum(1 for i in str(R) if i in "0246")
#     if cnt % 2 !=0:
#         R = R + "46"
#     else:
#         osti = conv((int(R) % 8)*5,8)
#         R = osti + R
#     R = int(R,8)
# print(R)
#     if R == N:
#         a.append(N)
# print(min(a))








