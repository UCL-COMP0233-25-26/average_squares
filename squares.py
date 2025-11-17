"""Computation of weighted average of squares."""
import argparse


def average_of_squares(list_of_numbers, list_of_weights=None):
    """ Return the (weighted) average of the squares of the input numbers.

    By default, all values are equally weighted. If `list_of_weights` is
    provided, the result is:

        sum(w_i * x_i**2) / sum(w_i)

    Examples
    --------
    >>> average_of_squares([1, 2, 4])
    7.0
    >>> average_of_squares([2, 4], [1, 0.5])
    8.0
    >>> average_of_squares([1, 2, 4], [1, 0.5])
    Traceback (most recent call last):
    ...
    AssertionError: weights and numbers must have same length
    """
    if list_of_weights is not None:
        assert len(list_of_weights) == len(list_of_numbers), \
            "weights and numbers must have same length"
        effective_weights = list_of_weights
    else:
        effective_weights = [1] * len(list_of_numbers)

    weighted_square_sum = 0.0
    weight_sum = 0.0
    for number, weight in zip(list_of_numbers, effective_weights):
        weighted_square_sum += weight * number * number
        weight_sum += weight

    return 0.0 if weight_sum == 0 else weighted_square_sum / weight_sum


def convert_numbers(list_of_strings):
    """Convert a list of strings into numbers, ignoring whitespace.

    Examples
    --------
    >>> convert_numbers(["4", " 8 ", "15 16", " 23    42 "])
    [4.0, 8.0, 15.0, 16.0, 23.0, 42.0]
    """
    all_numbers = []
    for s in list_of_strings:
        # Take each string in the list, split it into substrings separated by
        # whitespace, and collect them into a single list...
        all_numbers.extend([token.strip() for token in s.split()])
    # ...then convert each substring into a number
    return [float(number_string) for number_string in all_numbers]

def parse_args():
    """Parse command-line arguments for squares.py."""
    parser = argparse.ArgumentParser(
        description="Compute the (weighted) average of the squares of some numbers."
    )

    parser.add_argument(
        "numbers",
        nargs="+",  # numbers can be one or more
        help=(
            "Numbers whose squared (weighted) average will be computed. "
            "Whitespace inside a string is allowed, e.g. '1 2 3'."
        ),
    )

    parser.add_argument(
        "--weights",
        nargs="+",   # give one or more value like 0.1 0.2 0.1
        help=(
            "Optional weights for the numbers. "
            "Must have the same count as numbers. "
            "Whitespace inside a string is allowed, e.g. '0.1 0.2 0.3'."
        ),
    )

    return parser.parse_args()



if __name__ == "__main__":
    args = parse_args()    

    numbers = convert_numbers(args.numbers)
    
    if args.weights is None:
        weights = None
    else:
        weights = convert_numbers(args.weights)
    
    result = average_of_squares(numbers, weights)
    print(result)