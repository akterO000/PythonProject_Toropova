N = int(input("N: "))

while type(N) != int:
    try: N = int(N)
    except ValueError:
        print("Ошибка в значении N"); N = input("N: ")
        
if N <= 1:
    print("Ошибка")
else:
    K = 0
    total = 0
    while total + K + 1 <= N:
        K += 1
        total += K
    print(f"K = {K}, Сумма = {total}")
