from functools import partial

def square(x): return x * x
def scale(k, x): return k * x

def main(xs):
    ys = list(map(square, xs))
    by = partial(scale, 3)
    return sorted(ys, key=by)

main([1, 2, 3])
