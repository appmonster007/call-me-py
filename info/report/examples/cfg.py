"""Chapter 3: the CFG of one function, with a call, a branch and a try."""


def load(path, parse, fallback):
    try:
        data = parse(path)
    except ValueError:
        data = fallback()
    if data:
        return data
    return None
