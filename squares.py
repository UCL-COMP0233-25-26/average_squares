"""Computation of weighted average of squares."""


def average_of_squares(list_of_numbers, list_of_weights=None):
    """Return the (weighted) average of the squared values.

    By default, all values are equally weighted, but this can be changed
    by the list_of_weights argument.

    Examples
    --------
    Unweighted average of squares:
    >>> average_of_squares([1, 2, 4])
    7.0

    Weighted average of squares (divide by sum of weights):
    # 2^2*1 + 4^2*0.5 = 4 + 8 = 12; 12 / (1 + 0.5) = 8.0
    >>> average_of_squares([2, 4], [1, 0.5])
    8.0

    Mismatched lengths should raise:
    >>> average_of_squares([1, 2, 4], [1, 0.5])
    Traceback (most recent call last):
    AssertionError: weights and numbers must have same length
    """
    if list_of_weights is not None:
        assert len(list_of_weights) == len(list_of_numbers), \
            "weights and numbers must have same length"
        effective_weights = list_of_weights
    else:
        effective_weights = [1] * len(list_of_numbers)

    # weighted sum of squares
    weighted_sq_sum = sum(
        weight * number * number
        for number, weight in zip(list_of_numbers, effective_weights)
    )

    # average: divide by total weight (or count, since default weights are 1s)
    total_weight = sum(effective_weights)
    if total_weight == 0:
        raise ValueError("sum of weights must be > 0")

    return weighted_sq_sum / total_weight


def convert_numbers(list_of_strings):
    """Convert a list of strings into integers, extracting integers from each string.

    Whitespace and multiple spaces are allowed; multiple integers in one string
    are all extracted.

    Examples
    --------
    >>> convert_numbers(["4", " 8 ", "15 16", " 23    42 "])
    [4, 8, 15, 16, 23, 42]
    """
    all_numbers = []
    for s in list_of_strings:
        # Split on any whitespace, strip each token, and collect
        tokens = (token.strip() for token in s.split())
        for tok in tokens:
            try:
                all_numbers.append(int(tok))
            except ValueError:
                # ignore non-integer tokens
                continue
    return all_numbers


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description="Compute the weighted average of squares of given numbers."
    )

    # Positional argument: numbers (required)
    parser.add_argument(
        "numbers",
        nargs="+",
        type=float,
        help="Numbers to square and average."
    )

    # Optional argument: weights
    parser.add_argument(
        "--weights",
        nargs="+",
        type=float,
        help="Optional weights (must have same length as numbers)."
    )

    args = parser.parse_args()

    numbers = args.numbers
    weights = args.weights  # can be None if not provided

    result = average_of_squares(numbers, weights)
    print(result)
