from datetime import date


DIGITS = {
    "0": ["***", "* *", "* *", "* *", "***"],
    "1": ["  *", "  *", "  *", "  *", "  *"],
    "2": ["***", "  *", "***", "*  ", "***"],
    "3": ["***", "  *", "***", "  *", "***"],
    "4": ["* *", "* *", "***", "  *", "  *"],
    "5": ["***", "*  ", "***", "  *", "***"],
    "6": ["***", "*  ", "***", "* *", "***"],
    "7": ["***", "  *", "  *", "  *", "  *"],
    "8": ["***", "* *", "***", "* *", "***"],
    "9": ["***", "* *", "***", "  *", "***"],
    " ": ["   ", "   ", "   ", "   ", "   "],
}


WEEKDAYS = [
    "понедельник",
    "вторник",
    "среда",
    "четверг",
    "пятница",
    "суббота",
    "воскресенье",
]


def get_birth_date():
    while True:
        try:
            day = int(input("Введите день рождения: "))
            month = int(input("Введите месяц рождения: "))
            year = int(input("Введите год рождения: "))
            return date(year, month, day)
        except ValueError:
            print("Дата введена некорректно. Попробуйте еще раз.\n")


def get_weekday(birth_date):
    return WEEKDAYS[birth_date.weekday()]


def is_leap_year(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def calculate_age(birth_date):
    today = date.today()
    age = today.year - birth_date.year

    if (today.month, today.day) < (birth_date.month, birth_date.day):
        age -= 1

    return age


def print_date_as_stars(birth_date):
    date_text = birth_date.strftime("%d %m %Y")

    for row in range(5):
        line = []
        for symbol in date_text:
            line.append(DIGITS[symbol][row])
        print("  ".join(line))


def main():
    birth_date = get_birth_date()

    print("\nИнформация о дате рождения:")
    print(f"Дата рождения: {birth_date.strftime('%d %m %Y')}")
    print(f"День недели: {get_weekday(birth_date)}")
    print(f"Високосный год: {'да' if is_leap_year(birth_date.year) else 'нет'}")
    print(f"Возраст: {calculate_age(birth_date)}")

    print("\nДата рождения на электронном табло:")
    print_date_as_stars(birth_date)


if __name__ == "__main__":
    main()
