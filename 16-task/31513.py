from functools import lru_cache
@lru_cache(None)
def f(n):
    if n == 1:
        return 1
    if n>1:
        return n*f(n-1)
for n in range(1,3100):
    f(n)
print(f(3038) + 5* f(3037) // 3036)








