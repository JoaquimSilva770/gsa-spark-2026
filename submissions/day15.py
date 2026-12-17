def solution(P):
    if P < 0:
        return 0

    ways = [amount // 2 + 1 for amount in range(P + 1)]
    for coin in (5, 10, 20, 50, 100, 200):
        for amount in range(coin, P + 1):
            ways[amount] += ways[amount - coin]

    return ways[P]
