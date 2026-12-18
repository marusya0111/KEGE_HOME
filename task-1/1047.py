from itertools import permutations
graph = "EG EA AH HB BF GF GD DE AC CF CH".split()
matrix = "247 148 467 123 68 358 13 256".split()

print(*range(1,10))
for line in permutations("ABCDEFGH"):
    if all(str(line.index(i)+1) in matrix[line.index(j)] for i,j in graph ):
        print(*line)








