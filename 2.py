from math import gcd

def get_num():
    while 1:
        try:
            num = int(input('Введите целое число: '))
            return num
        except ValueError:
            print('Неверный формат числа! Введите целое число')

def check_gcd(
        num1: int,
        num2: int
    ):
    return gcd(num1, num2) == 1

def print_table(N: int):
    max_len = len(str(N))
    
    print(f"{'':<{max_len}}", end=' ')
    for j in range(1, N + 1):
        print(f"{j:<{max_len}}", end=' ')
    print()

    for i in range(1, N + 1):
        print(f"{i:<{max_len}}", end = ' ')
        for j in range(1, N + 1):
            if check_gcd(i, j):
                print(f"{'X':<{max_len}}", end = ' ')
            else:
                print(f"{'O':<{max_len}}", end = ' ')
        print()



N = get_num()
print_table(N)
