def square(x): return x * x
def double(x): return 2 * x
def triple(x): return 3 * x

def apply(f, v):
    return f(v)

apply(square, 1)
apply(double, 2)
apply(triple, 3)
apply(square, 4)
