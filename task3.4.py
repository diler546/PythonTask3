print("Програма вычисляет среднее арифметическое трех чисел\nВведите число 1: ")

try:
    num1=int(input())
    print("Введите число 2: ")
    num2=int(input())
    print("Введите число 3: ")
    num3=int(input())
except:
    print("Введите число")
else:
    avg = round((num1+num2+num3)/3)
    print(f"Cреднее арифметическое: {avg}")