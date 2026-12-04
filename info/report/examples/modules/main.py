import pkg
from pkg import run as go
from pkg.hooks import start

def task(): pass

go(task)
pkg.core.run(task)
start()
