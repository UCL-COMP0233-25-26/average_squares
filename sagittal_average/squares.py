"""Computation of weighted average of squares."""
import argparse


def average_of_squares(list_of_numbers, list_of_weights=None):
    """ Return the weighted average of a list of values.
    
    By default, all values are equally weighted, but this can be changed
    by the list_of_weights argument.
    
    Example:
    --------
    >>> average_of_squares([1, 2, 4])
    7.0
    >>> average_of_squares([2, 4], [1, 0.5])
    6.0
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
    squares = [
        weight * number * number
        for number, weight
        in zip(list_of_numbers, effective_weights)
    ]
    return sum(squares)


def convert_numbers(list_of_strings):
    """Convert a list of strings into numbers, ignoring whitespace.
    
    Example:
    --------
    >>> convert_numbers(["4", " 8 ", "15 16", " 23    42 "])
    [4, 8, 15, 16]

    """
    all_numbers = []
    for s in list_of_strings:
        # Take each string in the list, split it into substrings separated by
        # whitespace, and collect them into a single list...
        all_numbers.extend([token.strip() for token in s.split()])
    # ...then convert each substring into a number
    return [float(number_string) for number_string in all_numbers]


def main():
    """Main entry point for the command-line interface."""
    parser = argparse.ArgumentParser(description="Calculate the weighted average of squares.")
    parser.add_argument('numbers_file', metavar='file_numbers', type=str,
                        help='text file containing numbers (one per line)')
    parser.add_argument('--weights', '-w', metavar='file_weights', type=str,
                        help='text file containing weights (one per line, optional)', default=None)

    args = parser.parse_args()

    with open(args.numbers_file, 'r') as f:
        numbers_strings = f.read().splitlines()
    numbers = convert_numbers(numbers_strings)

    weights = None
    if args.weights is not None:
        with open(args.weights, 'r') as f:
            weights_strings = f.read().splitlines()
        weights = convert_numbers(weights_strings)

    result = average_of_squares(numbers, weights)

    print(result)


if __name__ == "__main__":
    main()
