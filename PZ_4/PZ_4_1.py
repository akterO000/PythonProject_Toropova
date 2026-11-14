A = int(input("A: "))
B = int(input("B: "))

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