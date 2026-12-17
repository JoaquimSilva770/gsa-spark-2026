"""Reconstruction of the set version I tested before using XOR."""


def solution_16(numbers) -> int:
    seen = set()

    for number in numbers:
        if number in seen:
            seen.remove(number)
        else:
            seen.add(number)

    return seen.pop()
