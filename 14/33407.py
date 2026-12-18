from string import printable as alph
for x in alph[:23]:
    num_1 = int(f"14353{x}17",23)
    num_2 = int(f"137{x}21",23)
    num = num_1 + num_2
    if num % 22 ==0:
        print(num//22)









