A, B = input("A: "), input("B: ")

while type(A) != int:
    try: A = int(A)
    except ValueError:
        print("Ошибка в значении A"); A = input("A: ")

while type(B) != int:
    try: B = int(B)
    except ValueError:
        print("Ошибка в значении B"); B = input("B: ")

if A >= B:
    print("Ошибка, A больше B")
else:
    i = B - 1
    N = 0
    while i > A:
        print(i, end=" ")
        N += 1
        i -= 1
    print("\nКоличество:", N)
