from datetime import datetime

def get_birthday_date():
    while 1:
        try: 
            date = input('Введите дату своего рождения в формате ДД.ММ.ГГГГ: ')
            birthday = datetime.strptime(date, '%d.%m.%Y')

            if birthday > datetime.now():
                print("Дата рождения не может быть в будущем")
                continue

            return birthday
        except ValueError:
            print('Неверный формат даты! Введите в формате ДД.ММ.ГГГГ')

def get_days_from_birthday():
    birthday = get_birthday_date()
    today = datetime.now()
    days = (today - birthday).days
    return days


print(get_days_from_birthday())
