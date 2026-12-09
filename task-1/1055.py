from itertools import permutations
graph = "CH HA AD DF BF CB EB EH EA FG GD".split()
matrix = "567 38 248 367 168 145 14 235".split()

print(*range(1,10))
for line in permutations("ABCDEFGH"):
    if all(str(line.index(i)+1) in matrix[line.index(j)] for i,j in graph):
        print(*line)

#
# 1 2 3 4 5 6 7 8 9
# H G F B A E C D








