"""Expected seconds to reach the opposite corner of an empty chessboard."""

import numpy as np


def move_probabilities(x, y):
    offsets = [(2, 1), (2, -1), (-2, 1), (-2, -1),
               (1, 2), (1, -2), (-1, 2), (-1, -2)]
    legal_moves = []
    for dx, dy in offsets:
        nx, ny = x + dx, y + dy
        if 1 <= nx <= 8 and 1 <= ny <= 8:
            legal_moves.append((nx, ny))

    probability = 1 / len(legal_moves)
    return {square: probability for square in legal_moves}


def expected_times():
    squares = [(x, y) for x in range(1, 9) for y in range(1, 9)]
    index = {square: i for i, square in enumerate(squares)}
    A = np.eye(64)
    b = np.ones(64)

    for square in squares:
        row = index[square]
        if square == (8, 8):
            b[row] = 0
            continue

        for destination, probability in move_probabilities(*square).items():
            column = index[destination]
            A[row, column] -= probability

    E = np.linalg.solve(A, b)
    return dict(zip(squares, E))


if __name__ == "__main__":
    start = expected_times()[1, 1]
    print(f"Expected time: {start:.9f} seconds. Rounded: {round(start)}.")
