a, b, c = input("a: "), input("b: "), input("c: ")

while type(a) != float:
    try: a = float(a)
    except ValueError:
        print("Ошибка в значении A"); a = input("a: ")

while type(b) != float:
    try: b = float(b)
    except ValueError:
        print("Ошибка в значении B"); b = input("b: ")

while type(c) != float:
    try: c = float(c)
    except ValueError:
        print("Ошибка в значении C"); c = input("c: ")

print("Такой треугольник существует" if a + b > c and a + c > b and b + c > a
      else "Такой треугольник НЕ существует")
