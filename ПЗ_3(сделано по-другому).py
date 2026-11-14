while True:
    try: x = float(input("Введите число Х: "))
    except ValueError:
        print("Ошибка! X введен неверно. ")
        continue
    break

while True:
    try: y = float(input("Введите число Y: "))
    except ValueError:
        print("Ошибка! Y введен неверно. ")
        continue
    break

if x > 0 and y < 0: print("Лежит в четвертой координатной четверти.")
else: print("Не лежит в четвертой координатной четверти.")

