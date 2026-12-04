"""The running example: one higher-order function, two callbacks."""


def square(x):
    return x * x


def double(x):
    return x * 2


def apply(f, v):
    return f(v)


apply(square, 1)
apply(double, 2)
