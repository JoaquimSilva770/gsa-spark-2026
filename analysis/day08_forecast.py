"""Two forecasts of two-thirds of the average guess, made before the result."""

import numpy as np


SEED = 20261130
TRIALS = 100_000
GUESSES = np.array([1, 10, 15, 22, 33, 37, 50])
UNAIDED = np.array([.13, .13, .18, .24, .18, .04, .10])
PROFILES = {
    "Low": np.array([.57, .16, .12, .10, .04, .01, 0]),
    "Mixed": np.array([.18, .19, .24, .24, .12, .03, 0]),
    "Near 33": np.array([.07, .07, .13, .24, .46, .03, 0]),
}


def targets(rng, guesses, probabilities, entrants):
    counts = rng.multinomial(entrants, probabilities)
    return 2 * (counts @ guesses) / (3 * entrants)


def first_run(trials=TRIALS, entrants=500):
    rng = np.random.default_rng(SEED)
    estimates = {}
    for name, profile in PROFILES.items():
        assisted_share = rng.triangular(.25, .50, .75, trials)[:, None]
        unaided = rng.dirichlet(35 * UNAIDED, trials)
        # All three profiles put zero mass on 50, so omit it from the draw.
        advice = rng.dirichlet(45 * profile[:-1], trials)
        advice = np.column_stack((advice, np.zeros(trials)))
        probabilities = (1 - assisted_share) * unaided + assisted_share * advice
        estimates[name] = targets(rng, GUESSES, probabilities, entrants)
    return estimates


def revised_run(trials=TRIALS, entrants=500):
    rng = np.random.default_rng(SEED)
    low_guesses = [0, 3, 8, 22]
    human_context_guesses = [10, 15, 20, 22, 25, 30]
    guesses = np.concatenate((GUESSES, low_guesses, human_context_guesses))

    # Hold the same draws fixed while varying the mix within the assisted group.
    unaided = rng.dirichlet(35 * UNAIDED, trials)
    low = rng.dirichlet(40 * np.array([.45, .20, .25, .10]), trials)
    human_context = rng.dirichlet(40 * np.array([.04, .10, .25, .40, .17, .04]), trials)
    assisted_share = rng.triangular(.25, .50, .75, trials)[:, None]

    estimates = {}
    for fraction_low in (0, .25, .50, .75, 1):
        probabilities = np.column_stack((
            unaided * (1 - assisted_share),
            low * (assisted_share * fraction_low),
            human_context * (assisted_share * (1 - fraction_low)),
        ))
        estimates[fraction_low] = targets(rng, guesses, probabilities, entrants)
    return estimates


def nearest_share(samples, guess):
    """Split an exact tie between the two equally close integers."""
    distance = np.abs(samples - guess)
    return np.mean(distance < .5) + .5 * np.mean(distance == .5)


if __name__ == "__main__":
    first = first_run()
    for name, samples in first.items():
        print(f"{name:>10}   median {np.median(samples):.2f}")
    for name, samples in [("Mixed", first["Mixed"]), ("Pooled", np.concatenate(list(first.values())))]:
        print(f"{name:>10}   nearest to 12: {nearest_share(samples, 12):.1%}"
              f"   nearest to 13: {nearest_share(samples, 13):.1%}")
    print("Low share within assisted guesses    p10   median    p90")
    for share, samples in revised_run().items():
        p10, median, p90 = np.quantile(samples, [.1, .5, .9])
        print(f"{share:>32.0%} {p10:>7.2f} {median:>8.2f} {p90:>6.2f}")
