import math

def part1(x, y):
    return (3 * x**4 + math.sqrt(y)) / (y + 2 * x)

def part2(x, y):
    return ((x + 2 * y)**2) / (3 * y**4 + math.sqrt(x))

x = int(input("Введите натуральное число x: "))
y = int(input("Введите натуральное число y: "))

z = part1(x, y) - part2(x, y)

print("Значение z:", z)
