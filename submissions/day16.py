def solution(numbers) -> int:
    tally = 0
    for number in numbers:
        tally ^= number
    return tally
