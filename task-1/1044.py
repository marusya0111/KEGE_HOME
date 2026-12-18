from itertools import permutations
graph = "HB HD DA AC BC HF FE EG GC GA".split()
matrix = "258 17 56 68 138 347 26 145".split()
print(*range(1,10))
for line in permutations("ABCDEFGH"):
    if all(str(line.index(i)+1) in matrix[line.index(j)] for i,j in graph):
        print(*line)

print(15+ 37)

















