def chunk_list(items: list, size: int) -> list[list]:
    if size <= 0:
        raise ValueError("Chunk size must be greater than 0")

    chunks = []
    for i in range(0, len(items), size):
        chunks.append(items[i : i + size])

    return chunks


# Test case
print(chunk_list([1, 2, 3, 4, 5, 6, 7], 3))  # Output: [[1, 2, 3], [4, 5, 6], [7]]