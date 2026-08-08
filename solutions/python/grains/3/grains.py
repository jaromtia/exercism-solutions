"""
There once was a wise servant who saved the life of a prince. The king promised to pay whatever the servant could dream up. Knowing that the king loved chess, the servant told the king he would like to have grains of wheat. One grain on the first square of a chessboard, with the number of grains doubling on each successive square.

Calculate the number of grains of wheat on a chessboard.

A chessboard has 64 squares. Square 1 has one grain, square 2 has two grains, square 3 has four grains, and so on, doubling each time.

Write code that calculates:

the number of grains on a given square
the total number of grains on the chessboard
"""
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
