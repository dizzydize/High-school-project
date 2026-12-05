# roulette_logic.py
# Simple functions for European roulette (numbers 0-36, one green zero).

RED_NUMBERS = [1, 3, 5, 7, 9, 12, 14, 16, 18, 19, 21, 23, 25, 27, 30, 32, 34, 36]


def get_color(number):
    if number == 0:
        return "Green"
    if number in RED_NUMBERS:
        return "Red"
    return "Black"


def get_parity(number):
    if number == 0:
        return "Zero"
    if number % 2 == 0:
        return "Even"
    return "Odd"


def get_dozen(number):
    if number == 0:
        return "Zero"
    if number <= 12:
        return "1st 12"
    if number <= 24:
        return "2nd 12"
    return "3rd 12"


def get_column(number):
    # The "2 to 1" columns: 1st col = 1, 4, 7 ... 34, 2nd col = 2, 5, 8 ... 35, 3rd col = 3, 6, 9 ... 36
    if number == 0:
        return "Zero"
    if number % 3 == 1:
        return "1st Col"
    if number % 3 == 2:
        return "2nd Col"
    return "3rd Col"


def get_half(number):
    if number == 0:
        return "Zero"
    if number <= 18:
        return "1-18"
    return "19-36"


def describe_number(number):
    """Return a list with all the info about one number, in sheet column order (B-G)."""
    return [
        number,
        get_color(number),
        get_parity(number),
        get_dozen(number),
        get_column(number),
        get_half(number),
    ]


# Quick test: run "python roulette_logic.py" to print every number
if __name__ == "__main__":
    for n in range(37):
        print(describe_number(n))
