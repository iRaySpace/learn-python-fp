from abc import ABC, abstractmethod

class Either(ABC):
    @abstractmethod
    def map(self, fn):
        pass

class Right(Either):
    def __init__(self, value):
        self.value = value

    def map(self, fn):
        return Right(fn(self.value))

    def __repr__(self):
        return f"Right({self.value})"

class Left(Either):
    def __init__(self, error):
        self.error = error

    def map(self, fn):
        return self

    def __repr__(self):
        return f"Left({self.error})"

print(Right("Ivan"))
print(Left("Not allowed to pass"))

print(Right(1).map(lambda x: x + 1))

db = {1: "Ivan"}

def find_user(id):
    if id not in db:
        return Left(f"No user {id} found")
    return Right(db.get(id))

print(find_user(1))