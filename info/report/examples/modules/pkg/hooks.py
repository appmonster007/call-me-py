from . import core      # a circular import: core imports hooks

def before():
    pass

def start():
    core.run(before)
