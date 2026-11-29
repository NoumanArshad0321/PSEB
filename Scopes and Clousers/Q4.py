def merge_unique(list1: list, list2: list) -> list:
    result = []

    for item in list1 + list2:
        if item not in result:
            result.append(item)

    return sorted(result)

print(merge_unique([3, 1, 5], [5, 2, 3]))