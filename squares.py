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


def read_numbers_from_file(file_path):
    """Read a text file and convert its numeric contents into floats."""
    with open(file_path, encoding="utf-8") as handle:
        lines = handle.readlines()
    return convert_numbers(lines)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Compute the (optionally weighted) average of squares of given numbers."
    )
    parser.add_argument(
        "numbers_file",
        metavar="FILE_NUMBERS",
        help="包含数字的文本文件路径（每行一个或以空白分隔），例如: numbers.txt",
    )
    parser.add_argument(
        "--weights",
        dest="weights_file",
        metavar="FILE_WEIGHTS",
        help="可选的权重文件路径（数量需与数字一致），例如: --weights weights.txt",
    )

    args = parser.parse_args()

    numbers = read_numbers_from_file(args.numbers_file)
    weights = (
        read_numbers_from_file(args.weights_file) if args.weights_file else None
    )

    result = average_of_squares(numbers, weights)

    print(result)