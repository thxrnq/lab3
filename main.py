import math
# -----1 задание-----
x = float(input("введите x: "))
y = float(input("введите y: "))
if x + y == 0:
    print("деление на ноль: x + y = 0")
else:
    z = (math.exp(x) + math.exp(y)) / (x + y)
    print("z =", z)

# --------------задание 2-------------
a = 0.361
x = float(input("Введите x для задания 2: "))
if x < -2.5:
    y = a * math.sin(2 * x + 1) ** 2
elif x < 4:
    y = x * math.sin(x * a)
else:
    y = math.exp(x)
print("y =", y)