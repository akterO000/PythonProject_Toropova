# Даны числа х, у. Проверить истинность высказывания: "Точка с координатами (х, у) лежит в четвёртой координатной четверти".

x, y = input("x: "), input("y: ")

while type(x) != float:
    try: x = float(x)
    except ValueError:
        print("Ошибка! X введен неверно. "); x = input("x: ")

while type(y) != float:
    try: y = float(y)
    except ValueError:
        print("Ошибка! Y введен неверно. "); y = input("y: ")

print("да, лежит в четвертой координатной четверти." if x > 0 and y < 0
      else "нет, не лежит в четвертой координатной четверти.")

