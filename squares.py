"""Computation of weighted average of squares."""

import argparse

def average_of_squares(list_of_numbers, list_of_weights=None):
    """Return the weighted average of a list of values."""
    if list_of_weights is not None:
        assert len(list_of_weights) == len(list_of_numbers), \
            "weights and numbers must have same length"
        effective_weights = list_of_weights
    else:
        effective_weights = [1] * len(list_of_numbers)

    squares = [
        w * n * n
        for n, w in zip(list_of_numbers, effective_weights)
    ]
    return sum(squares)


def convert_numbers(list_of_strings):
    """Convert a list of strings into numbers, ignoring whitespace."""
    all_numbers = []
    for s in list_of_strings:
        all_numbers.extend([token.strip() for token in s.split()])
    return [float(x) for x in all_numbers]


def read_numbers_from_file(filename):
    """Read lines from a file and convert to list of floats."""
    with open(filename, "r") as f:
        lines = f.readlines()
    return convert_numbers(lines)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Compute weighted average of squares."
    )

    parser.add_argument("numbers_file", help="File containing numbers")
    parser.add_argument(
        "--weights",
        help="File containing weights (optional)",
        default=None
    )

    args = parser.parse_args()

    numbers = read_numbers_from_file(args.numbers_file)

    if args.weights:
        weights = read_numbers_from_file(args.weights)
    else:
        weights = None

    result = average_of_squares(numbers, weights)
    print(result)
