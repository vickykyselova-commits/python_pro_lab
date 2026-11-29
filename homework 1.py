# age = int(input("Введіть свій вік:"))
# if age > 18:
#     print("Вхід дозволено!")
# else: 
#     print("Вхід заборонено!")

number = int(input("Введіть число:"))
factorial = 1

for i in range(1, number + 1):
 factorial = factorial * i

print("Факторіал числа:", factorial)