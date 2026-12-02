"""NetAcad lab 4.3.7: Prime numbers (AI-assisted solution)."""


def is_prime(num):
    """Return whether an integer greater than one has no smaller divisors."""
    if num < 2:
        return False

    divisor = 2
    while divisor * divisor <= num:
        if num % divisor == 0:
            return False
        divisor += 1

    return True


if __name__ == "__main__":
    for i in range(1, 20):
        if is_prime(i + 1):
            print(i + 1, end=" ")
    print()
