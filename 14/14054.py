# a= []
# num = 2*2187**567 + 729**566 - 2*243**565 + 81**564 - 2*27**563 - 6561
# cnt = 0
# while num:
#     if num % 5 == 4:
#             cnt += 1
#             num= num//5
# print(cnt)


a = []
num = 2*2187**567 + 729**566 - 2*243**565 + 81**564 - 2*27**563 - 6561
cnt = 0
while num:
    if num%5 == 4:
        cnt+=1
    num = num//5
print(cnt)













