def square(x): return x * x

def make():
    return square

def use(f):
    return f(1)

use(make())
