import os
from turtle import st


def get_num():
    while 1:
        try:
            return int(input('Введите число: '))
        except ValueError:
            print('Введите целое число!')

def get_file_name():
    while 1:
        file_name = input('Введите имя файла: ')
        if os.path.isfile(file_name) and file_name.endswith('.txt'):
            return file_name
        print("Такого файла не существует")

def get_info_from_file(file_name: str):
    student_teams = dict()
    with open(file_name, 'r') as f:
        for line in f:
            name, points, team_num = line.split(",")

            if int(team_num) not in student_teams:
                student_teams[int(team_num)] = []

            student_teams[int(team_num)].append((name.strip(), int(points)))

    return student_teams

def sort_teams(student_teams: dict[int, list[tuple[str, int]]]):
    result = dict()

    for team_num in student_teams.keys():
        sorted_students = sorted(student_teams[team_num], key=lambda x: x[1], reverse=True)
        result[team_num] = sorted_students

    for team_num in result.keys():
        print(f"Команда {team_num}: ")
        for student in result[team_num]:
            print(f"\t{student[0]}: {student[1]}")


def write_students_better_than_n(teams: dict[int, list[tuple[str, int]]], N: int):
    all_members = []
    for members in teams.values():
        all_members.extend(members)

    filtered = list(filter(lambda x: x[1] > N, all_members))

    with open("res.txt", "w") as f:
        for name, points in filtered:
            f.write(f"{name}\n")


N = get_num()
file_name = get_file_name()
students = get_info_from_file(file_name)
sort_teams(students)
write_students_better_than_n(students, N)