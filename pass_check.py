def length_of_password(password):
    return 2 * (len(password) >= 12)


def has_digit(password):
    return 2 * (not password.isdigit())


def has_letters(password):
    return 2 * (not password.isalpha())


def has_upper_letters(password):
    return 2 * (not password.isupper())


def has_lower_letter(password):
    return -2 * (password.islower())


def has_symbols(password):
    return 2 * any(not symbol.isdigit() and not symbol.isalpha() for symbol in password)


def main():
    password = input("Введите пароль: ")
    score = 0

    all_checks = [
        length_of_password,
        has_digit,
        has_letters,
        has_upper_letters,
        has_lower_letter,
        has_symbols
    ]

    for check in all_checks:
        score += check(password)

    print("Рейтинг пароля: ", score)


if __name__ == "__main__":
    main()
