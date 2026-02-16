import os

def get_num():
    while 1:
        try:
            num = int(input('Введите целое положительное число: '))
            if num < 0:
                continue    
            return num
        except ValueError:
            print('Неверный формат числа! Введите целое положительное число')

def get_input_file():
    while 1:
        file_name = input('Введите название файла: ')
        if os.path.isfile(file_name) and file_name.endswith(".txt"):
            return file_name
        
        print('Файл не найден! Попробуйте еще раз')

def get_info_from_file(file_name: str):
    with open(file_name, 'r') as f:
        students_stat = {}
        for line in f:
            name, score = line.split()
            students_stat[name] = int(score)
        return students_stat
    
def sort_students_by_name(students_stat: dict):
    lst = sorted(students_stat.items(), key=lambda x: x[0])
    for i in lst:
        print(i[0], i[1])
    

def sort_students_by_score(students_stat: dict):
    lst = sorted(students_stat.items(), key=lambda x: x[1], reverse=True)
    for i in lst:
        print(i[0], i[1])


def write_info_to_file(
        N: int,
        students_stat: dict
    ):
    with open("res.txt", 'w') as f:
        for name, score in students_stat.items():
            if score > N:
                f.write(f'{name} {score}\n')
    
def main():
    N = get_num()
    file_name = get_input_file()
    students_stat = get_info_from_file(file_name)

    print('Список студентов по фамилиям:')
    sort_students_by_name(students_stat)
    print()

    print('Список студентов по баллам:')
    sort_students_by_score(students_stat)
    
    write_info_to_file(N, students_stat)


main()