from itertools import permutations
graph = "BD DG GA AF FH HC BC ED EB GF EH".split()
matrix = "234 157 147 138 268 58 23 456".split()

print(*range(1,10))
for line in permutations ("ABCDEFGH"):
    if all(str(line.index(i)+1) in matrix [line.index(j)] for i,j in graph):
        print(*line)


# 1 2 3 4 5 6 7 8 9
# E H B D F A C G

4 




