class Maybe:
    def __init__(self, value, is_valid=True):
        self.value = value
        self.is_valid = is_valid

    def bind(self, f):
        if not self.is_valid:
            return self
        return f(self.value)

    def __repr__(self):
        if not self.is_valid:
            return "Nothing"
        return f"Just({self.value})"

m = Maybe(5)
print(m)
print(m.bind(lambda x: Maybe(x + 5)))

print(Maybe(5, False).bind(lambda x: x + 5))

result = Maybe(5).bind(lambda x: Maybe(x + 5)).bind(lambda x: Maybe(x * 2))
print(result)

result2 = Maybe(None, False).bind(lambda x: Maybe(x + 5)).bind(lambda x: Maybe(x * 2))
print(result2)

def safe_divide(x, y):
    if y == 0:
        return Maybe(None, is_valid=False)
    return Maybe(x / y)

print(Maybe(10).bind(lambda x: safe_divide(x, 5)))
print(Maybe(10).bind(lambda x: safe_divide(x, 0)))
