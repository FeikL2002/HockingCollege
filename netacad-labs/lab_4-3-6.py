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


def day_of_year(year, month, day):
    month_length = days_in_month(year, month)
    if month_length is None or type(day) is not int:
        return None
    if not 1 <= day <= month_length:
        return None
    total = day
    for earlier_month in range(1, month):
        total += days_in_month(year, earlier_month)
    return total


test_cases = [
    (2025, 1, 1, 1), (2000, 2, 29, 60), (1900, 3, 1, 60),
    (2000, 3, 1, 61), (2025, 12, 31, 365), (2000, 12, 31, 366),
    (1900, 2, 29, None), (2025, 4, 31, None), (2025, 1, 0, None),
    (2025, 13, 1, None), (1581, 1, 1, None),
]
for year, month, day, expected in test_cases:
    assert day_of_year(year, month, day) == expected, (year, month, day)

print("December 31, 2000:", day_of_year(2000, 12, 31))
print("February 29, 1900:", day_of_year(1900, 2, 29))
print("All", len(test_cases), "test cases passed.")
