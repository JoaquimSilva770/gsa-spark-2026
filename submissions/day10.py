def solution(N, t, P):
    import math

    queue_size = N
    time = t
    no_jump_prob = 1 - P
    X = min(queue_size, time)

    if X == 0:
        return 0.0
    else:
        expected_jumps = 1 - no_jump_prob ** time

        for i in range(2, X + 1):
            person_probability = 0

            for j in range(i, time + 1):
                prob_start = math.comb(j - 2, i - 2) * (P ** (i - 1)) * (no_jump_prob ** (j - i))
                prob_given_start = 1 - no_jump_prob ** (time - j + 1)
                person_probability += prob_start * prob_given_start

            expected_jumps += person_probability

    return round(expected_jumps, 6)
