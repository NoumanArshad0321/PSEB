def is_even(n):
    if n % 2 == 0:
        return True
    else:
        return False


def is_prime(n):
    if n <= 1:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False

    return True


def digit_sum(n):
    total = 0

    for digit in str(n):
        total = total + int(digit)

    return total


def analyze(n):
    even = is_even(n)
    prime = is_prime(n)
    digits = len(str(n))
    total = digit_sum(n)

    text = str(n)

    if text == text[::-1]:
        palindrome = True
    else:
        palindrome = False

    return (even, prime, digits, total, palindrome)


print(analyze(121))
print(analyze(13))