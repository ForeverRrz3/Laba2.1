
def get_num():
    while 1:
        try:
            return int(input('Введите число: '))
        except ValueError:
            print('Введите целое число!')

def get_subseq_num(num: int):
    max_num = num
    while num != 1:
        print(num, end=" -> ")
        if num % 2 == 0:
            num = num // 2
        else:
            num = 3 * num + 1
        max_num = max(num, max_num)
    print(1)
    print(f'Максимальное число последовательности: {max_num}')


get_subseq_num(get_num())