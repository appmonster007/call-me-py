from . import hooks

def run(f):
    hooks.before()
    return f()
