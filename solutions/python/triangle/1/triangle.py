"""
Determine if a triangle is equilateral, isosceles, or scalene.
"""
def is_triangle(sides):
    a = sides[0]
    b = sides[1]
    c = sides[2]

    # Must be 3 sides
    # All sides to be of length > 0 
    # Sum of the lengths of any two sides must be greater than or equal to the length of the third side
    return len(sides) == 3 and all(side > 0 for side in sides) and (a+b >= c and b+c >= a and a+c >= b)

        
def equilateral(sides):
    """
    An equilateral triangle has all three sides the same length.
    """

    return is_triangle(sides) and len(set(sides)) == 1


def isosceles(sides):
    """
    An isosceles triangle has at least two sides the same length. (It is sometimes specified as having exactly two sides the same length, but for the purposes of this exercise we'll say at least two.)
    """

    return is_triangle(sides) and len(set(sides)) < 3
    
    pass


def scalene(sides):
    """
    A scalene triangle has all sides of different lengths.
    """
    return is_triangle(sides) and len(set(sides)) == 3
    
    pass
