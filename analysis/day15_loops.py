"""My six-loop count before the time limit led me to dynamic programming."""


def solution(P) -> int:
    tally = 0
    for i in range(0, P // 200 + 1):
        remaining_200P = P - i * 200
        max_100p = remaining_200P // 100
        for j in range(0, max_100p + 1):
            remaining_100P = remaining_200P - j * 100
            max_50P = remaining_100P // 50
            for k in range(0, max_50P + 1):
                remaining_50P = remaining_100P - k * 50
                max_20P = remaining_50P // 20
                for l in range(0, max_20P + 1):
                    remaining_20P = remaining_50P - l * 20
                    max_10P = remaining_20P // 10
                    for m in range(0, max_10P + 1):
                        remaining_10P = remaining_20P - m * 10
                        max_5P = remaining_10P // 5
                        for n in range(0, max_5P + 1):
                            remaining_5P = remaining_10P - n * 5
                            max_2P = remaining_5P // 2
                            tally += max_2P + 1
    return tally
