n = int(input("Введите количество элементов списка N: "))

a = []
i = 0
while i < n:
    x = float(input("Введите вещественное число: "))
    a.append(x)
    i = i + 1

count = 0
for num in a:
    if abs(num) < 20:
        count = count + 1

min_index = 0
max_index = 0

i = 1
while i < n:
    if a[i] < a[min_index]:
        min_index = i
    if a[i] > a[max_index]:
        max_index = i
    i = i + 1

a[min_index], a[max_index] = a[max_index], a[min_index]

print("Количество элементов, у которых модуль меньше 20:", count)
print("Список после обмена минимального и максимального элементов:", a)
