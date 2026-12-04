"""Chapter 1: a function value goes in, comes back out, and is called."""


def square(x):
    return x * x


def double(x):
    return x * 2


def pick(f):
    return f


def area(side):
    return pick(square)(side)


def scale(size):
    return pick(double)(size)


area(3)
scale(4)
