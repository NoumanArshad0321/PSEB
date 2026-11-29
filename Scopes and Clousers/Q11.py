def total_expense(*amounts, budget=5000):
    total = 0

    for amount in amounts:
        total = total + amount

    left = budget - total

    if left >= 0:
        status = "Within budget"
    else:
        status = "Over budget"

    return (total, left, status)


print(total_expense(1200, 800, 2500))
print(total_expense(3000, 2500))