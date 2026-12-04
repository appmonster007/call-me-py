def square(x): return x * x
def double(x): return 2 * x

def apply(f, v):
    return f(v)

def run(f, v):
    return apply(f, v)

run(square, 1)
run(double, 2)
