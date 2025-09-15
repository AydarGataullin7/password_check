password = input("Ведите пароль: ")
score = 0


def length_of_password(password):
    return 2 if len(password) >= 12 else 0


def has_digit(password):
    return 0 if password.isdigit() else 2


def has_letters(password):
    return 0 if password.isalpha() else 2


def has_upper_letters(password):
    return 0 if password.isupper() else 2


def has_lower_letter(password):
    return -2 if password.islower() else 0


def has_symbols(password):
    return 2 if any(not symbol.isdigit() and not symbol.isalpha() for symbol in password) else 0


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
