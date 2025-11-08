"""Computation of weighted average of squares."""


def average_of_squares(list_of_numbers, list_of_weights=None):
    """Return the (weighted) average of the squares of the given numbers.

    If `list_of_weights` is given, we compute
        sum(w_i * x_i^2) / sum(w_i)
    otherwise we compute the simple average
        sum(x_i^2) / n.

    Examples
    --------
    >>> average_of_squares([1, 2, 4])
    7.0
    >>> average_of_squares([2, 4], [1, 0.5])
    8.0
    >>> average_of_squares([1, 2, 4], [1, 0.5])
    Traceback (most recent call last):
    AssertionError: weights and numbers must have same length
    """
    assert len(list_of_numbers) > 0, "numbers must be non-empty"

    if list_of_weights is not None:
        assert len(list_of_weights) == len(list_of_numbers), \
            "weights and numbers must have same length"
        weights = list_of_weights
        denom = sum(weights)
    else:
        weights = [1] * len(list_of_numbers)
        denom = len(list_of_numbers)

    num = sum(w * x * x for x, w in zip(list_of_numbers, weights))
    return num / denom


def convert_numbers(list_of_strings):
    """Convert a list of strings into numbers, ignoring whitespace.

    Splits on any whitespace and converts tokens to `int` when possible,
    otherwise to `float`.

    Examples
    --------
    >>> convert_numbers(["4", " 8 ", "15 16", " 23    42 "])
    [4, 8, 15, 16, 23, 42]
    >>> convert_numbers(["1.5", " 2 ", "3.0"])
    [1.5, 2, 3.0]
    """
    def _to_number(tok):
        try:
            return int(tok)
        except ValueError:
            return float(tok)

    tokens = []
    for s in list_of_strings:
        tokens.extend(s.split())
    return [_to_number(t) for t in tokens]


if __name__ == "__main__":
    numbers_strings = ["1","2","4"]
    weight_strings = ["1","1","1"]

    numbers = convert_numbers(numbers_strings)
    weights = convert_numbers(weight_strings)

    result = average_of_squares(numbers, weights)
    print(result)
