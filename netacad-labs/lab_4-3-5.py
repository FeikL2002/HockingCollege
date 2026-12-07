def is_year_leap(year):
    if year % 100 == 0:
        return year % 400 == 0
    return year % 4 == 0


def days_in_month(year, month):
    if type(year) is not int or type(month) is not int:
        return None
    if year < 1582 or not 1 <= month <= 12:
        return None
    if month == 2 and is_year_leap(year):
        return 29
    days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    return days[month - 1]


test_cases = [
    (1900, 2, 28), (2000, 2, 29), (2016, 1, 31), (1987, 11, 30),
    (2024, 2, 29), (2025, 4, 30), (1582, 12, 31), (1581, 12, None),
    (2025, 0, None), (2025, 13, None),
]
for year, month, expected in test_cases:
    actual = days_in_month(year, month)
    status = "OK" if actual == expected else "Failed"
    print(year, month, "->", actual, status)
