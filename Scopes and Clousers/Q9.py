def is_valid_mobile(number):
    if len(number) != 12:
        return False

    if number[0:2] != "03":
        return False

    if number[4] != "-":
        return False

    for i in range(len(number)):
        if i == 4:
            continue

        if not number[i].isdigit():
            return False

    return True


print(is_valid_mobile("0300-1234567"))  # True
print(is_valid_mobile("0300 1234567"))  # False
print(is_valid_mobile("1300-1234567"))  # False
print(is_valid_mobile("030012345"))       # False