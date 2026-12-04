def on_save(): pass
def on_load(): pass
def on_quit(): pass

def register(registry, f):
    registry.append(f)

handlers = []
register(handlers, on_save)
for h in handlers:
    h()

a = [on_load]
b = [a, on_quit]
a.append(b)
for x in a:
    x()

class Order: pass
def on_order(o): pass
table = {Order: on_order}
table[Order](Order())
