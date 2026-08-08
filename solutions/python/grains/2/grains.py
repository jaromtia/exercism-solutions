def square(number):
    """
    Returns 2 to the power of the number given
    """
    if number < 1 or number > 64:
        raise ValueError("square must be between 1 and 64")
    return 2 ** (number-1)


def total():
    """
    From the total squares of the chessboard it adds every square as it is being doubled.
    """
    min_squares, max_squares, total_grains = 1, 64, 0

    for number in range(min_squares,max_squares+1):
        total_grains += square(number)

    return total_grains
