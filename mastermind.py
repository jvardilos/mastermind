import random
from collections import Counter

# Have a god create a list of 4 numbers at random, 1-9 to rep colors
def cthulu():
    # randint(1, 9) includes 9; randrange(1, 9) would only go to 8
    return [random.randint(1, 9) for _ in range(4)]

# Have a guesser move along a set algorithm, naive first
# (later you can use `results` to be smarter)
def guess(results: dict) -> list[int]:
    # super naive: random 4-digit guess from 1–9
    return [random.randint(1, 9) for _ in range(4)]

# check position, color/number match
# return (num_exact, num_color_only)
def score_guess(code: list[int], attempt: list[int]) -> tuple[int, int]:
    # exact matches (correct color and position)
    exact = sum(c == a for c, a in zip(code, attempt))

    # color matches (ignoring position) using Counters
    code_counts = Counter(code)
    attempt_counts = Counter(attempt)

    total_color_matches = sum(
        min(code_counts[val], attempt_counts[val])
        for val in code_counts
    )

    # color-only matches (correct color, wrong position)
    color_only = total_color_matches - exact

    return exact, color_only

# optional: if you literally want a single "score" with 1 & 2 weights:
def score_value(exact: int, color_only: int) -> int:
    # 2 for correct color & position, 1 for correct color only
    return 2 * exact + 1 * color_only

# have a max amount of checks, 8
def main():
    random.seed()
    code = cthulu()
    results: dict[int, dict] = {}

    print(f"(Debug) Secret code: {code}")

    for turn in range(1, 9):  # turns 1..8
        attempt = guess(results)
        exact, color_only = score_guess(code, attempt)
        value = score_value(exact, color_only)

        results[turn] = {
            "guess": attempt,
            "exact": exact,
            "color_only": color_only,
            "score": value,
        }

        print(
            f"Turn {turn}: guess={attempt}, "
            f"exact={exact}, color_only={color_only}, score={value}"
        )

        if exact == 4:
            print("Solved the code!")
            break

    return results

if __name__ == "__main__":
    all_results = main()
    print("\nFinal results dict:")
    print(all_results)
