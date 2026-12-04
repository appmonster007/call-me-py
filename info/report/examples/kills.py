def square(x): return x * x
def double(x): return 2 * x
def other(): pass

def outer(flag):
    f = square
    def use_double():
        nonlocal f
        f = double
    use_double()
    f(1)
    f = square
    cb = use_double if flag else other
    cb()
    f(2)

g = square
def h(cb=g):
    return cb(1)
g = double

outer(True)
h()
