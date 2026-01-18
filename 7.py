numbers = [10, 20, 30, 40, 50]
n = int(input('Введите число'))
for i in range(len(numbers)):
    if numbers[i] == n:
        print(i)
        break
else:
    print("Нет такого числа")