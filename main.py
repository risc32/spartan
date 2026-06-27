from spartan import *

app = App("SpartanDB Tests")

class A:
    def __init__(self, b):
        self.a = self
        self.b = b

class B:
    def __init__(self, a):
        self.a = a
        self.b = self

tester = A(B("privetiki"))

print(get_all_fields(tester))