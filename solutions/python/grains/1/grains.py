def square(number):
    if number < 1 or number > 64:
        raise ValueError("square must be between 1 and 64")
    return 2 ** (number-1)


def total():
    min_squares, max_squares, total_grains = 1, 64, 0

    for i in range(min_squares,max_squares+1):
        total_grains += square(i)

    return total_grains
