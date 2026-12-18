# f = open("1")
# # 2 2 3 3 4 5 6
# k = 0
# for s in f:
#     a = [int(x) for x in s.split()]
#     a_2 = [x for x in a if a.count(x) == 2]
#     a_os = [x for x in a if a.count(x) == 1]
#     if len(a_os) == 3 and len(a_2) == 4 and ((max(a_os) + min(a_os))/2 < max(a_2)):
#         k +=1
# print(k)

f = open("1")
# 2 2 3 3 4 5 6
k = 0
for s in f:
    a = [int(x) for x in s.split()]
    a_2 = [x for x in a if a.count(x) == 2]
    a_os = [x for x in a if a.count(x) == 1]
    if len(a_os) == 3 and len(a_2) == 4 and (max(a_os) + min(a_os)) / 2 < max(a_2):
        k += 1
print(k)








