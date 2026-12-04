import sys

def one(x): pass
def two(x, y): pass

f = one if sys.argv else two
f(1)
f(1, 2)
