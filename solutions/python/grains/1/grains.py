def square(number):
    if number >= 1 and number < 65:
        return 2 ** (number - 1)
    raise ValueError("square must be between 1 and 64")


def total():
    return sum(square(i) for i in range(1, 65))
