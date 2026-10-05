import math
# -----1 задание-----
x = float(input("введите x: "))
y = float(input("введите y: "))
if x + y == 0:
    print("деление на ноль: x + y = 0")
else:
    z = (math.exp(x) + math.exp(y)) / (x + y)
    print("z =", z)