class Box:
    def __init__(self, value):
        self.value = value
    def map(self, f):
        return Box(f(self.value))
    def __repr__(self):
        return f"Box({self.value})"

b = Box(5)
b = b.map(lambda x: x + 10)
print(b)
print(Box(3).map(str).map(lambda s: s + "!"))
print(Box(5).map(lambda x: Box(x * 2)))