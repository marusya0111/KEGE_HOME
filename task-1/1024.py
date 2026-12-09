from itertools import permutations

graph = "AH HF FE ED DG GA HB FB BC CG".split()
matrix = "478 38 256 15 34 37 168 127".split()

print(*range(1,10))
for line in permutations("ABCDEFGH"):
    if all(str(line.index(i)+1) in matrix [line.index(j)] for i,j in graph):
        print(*line)







