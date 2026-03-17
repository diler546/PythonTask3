print("Програма вычисляет линейное уравнение ax+b=0\nВвелите аргумент a: ")

a=0
b=0
try:
    a = int(input())
    print("Ввелите аргумент b: ")
    b = int(input())
except:
    print("Введите число")
else:
    if a ==0:
        print("Деление на 0")
    else:
        x = -b/a
        print(f"Ответ: {x}")
