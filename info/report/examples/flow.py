def square(x): return x * x
def double(x): return 2 * x
def triple(x): return 3 * x
def log(): pass

def run(flag):
    f = square
    if flag:
        f = double
    else:
        log()
    f(1)
    f = triple
    f(2)
    return lambda: f(3)

run(True)()
