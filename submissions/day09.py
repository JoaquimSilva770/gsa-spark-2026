def solution(A, B):
    import math

    best_divisor_sum = 0
    result = max(A, 1)

    if A == B == 0:
        raise ValueError("The interval contains no positive integers")
    else:
        for i in range(max(1, A), B + 1):
            sum = 0

            for j in range(1, math.isqrt(i) + 1):
                if i % j == 0 and j != i:
                    sum += j
                    compliment = i // j

                    if compliment != i and compliment != j:
                        sum += compliment

            if sum * result > best_divisor_sum * i:
                best_divisor_sum = sum
                result = i

        return result
