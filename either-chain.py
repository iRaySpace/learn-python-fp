from abc import ABC, abstractmethod
from typing import Generic, TypeVar, Callable, List

R = TypeVar("R") # Right
L = TypeVar("L") # Left
RS = TypeVar("RS") # Result after map/chain

class Either(ABC, Generic[R, L]):
    @abstractmethod
    def map(self, fn: Callable[[R], RS]) -> "Either[RS, L]":
        pass

    @abstractmethod
    def chain(self, fn: Callable[[R], "Either[RS, L]"]) -> "Either[RS, L]":
        pass

class Right(Either[R, L]):
    def __init__(self, value: R) -> None:
        self.value = value

    def map(self, fn: Callable[[R], RS]) -> "Either[RS, L]":
        return Right(fn(self.value))

    def chain(self, fn: Callable[[R], "Either[RS, L]"]) -> "Either[RS, L]":
        return fn(self.value)

    def __repr__(self) -> str:
        return f"Right({self.value})"

class Left(Either[R, L]):
    def __init__(self, error: L) -> None:
        self.error = error

    def map(self, fn: Callable[[R], RS]) -> "Either[RS, L]":
        return self # type: ignore[return-value]

    def chain(self, fn: Callable[[R], "Either[RS, L]"]) -> "Either[RS, L]":
        return self # type: ignore[return-value]

    def __repr__(self) -> str:
        return f"Left({self.error})"

def bad_fn(x: int) -> str:
    return str(x)

def good_fn(x: int) -> Either[str, str]:
    if x == 15:
        return Left("15 is not allowed")
    return Right(str(x + 5))


# Right(5).chain(bad_fn)
# Squiggles

print(Right(10).chain(good_fn))
print(Right(15).chain(good_fn))

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __repr__(self):
        return f"Person(name={self.name},age={self.age})"

def validate_not_more_than_100(p: Person) -> Either[Person, str]:
    if p.age > 100:
        return Left("You are so healthy!")
    return Right(p)

def validate_not_ivan(p: Person) -> Either[Person, str]:
    if p.name == "Ivan":
        return Left("Nice using my name!")
    return Right(p)

def validate_person(p: Person) -> Either[Person, List[str]]:
    results = [
        validate_not_more_than_100(p),
        validate_not_ivan(p)
    ]

    errors: List[str] = []
    for r in results:
        if isinstance(r, Left):
            errors.append(r.error)

    if errors:
        return Left(errors)
    return Right(p)

i = Right(Person("Ivan", 19))
print(i)

print(Right(Person("Ivan", 19)).chain(validate_not_more_than_100).chain(validate_not_ivan))
print(Right(Person("John", 101)).chain(validate_not_more_than_100).chain(validate_not_ivan))
print(validate_person(Person("Ivan", 1001)))
