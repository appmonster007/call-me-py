def square(x): return x * x
def double(x): return 2 * x

def make(f):
    def inner(x):
        return f(x)
    return inner

make(square)(1)
make(double)(2)
