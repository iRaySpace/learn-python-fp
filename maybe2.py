from abc import ABC, abstractmethod

# Abstract class
class Maybe(ABC):
    def __init__(self, value):
        self.value = value

    @abstractmethod
    def map(self, fn):
        pass

class Just(Maybe):
    def map(self, fn):
        return Just(fn(self.value))

    def __repr__(self):
        return f"Just({self.value})"

class Nothing(Maybe):
    def __init__(self):
        super().__init__(None)

    def map(self, fn):
        return self

    def __repr__(self):
        return "Nothing"

data = {
    1: "Juan",
    2: "John",
    3: "Ivan",
}

def find_user(id):
    if id not in data:
        return Nothing()
    return Just(data.get(id))

print(find_user(3))