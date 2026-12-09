from itertools import permutations
graph = "EA EH HG GC CF AF ED DB DF BG HB".split()
matrix = "367 568 18 58 247 127 156 234".split()

print(*range(1,10))
for line in permutations ("AEHGCDFB"):
    if all(str(line.index(i)+1) in matrix [line.index(j)] for i,j in graph):
        print(*line)














