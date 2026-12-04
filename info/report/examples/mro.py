import sys

class A:
    def run(self): pass

class B:
    def run(self): pass

Base = A if sys.argv else B

class S(Base):
    if sys.argv:
        def run(self): pass

S().run()
