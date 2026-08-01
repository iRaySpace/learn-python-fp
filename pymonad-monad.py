from pymonad.list import ListMonad, _List
from pymonad.either import Either, Right, Left
from pymonad.tools import curry
from typing import Callable
from functools import reduce

# Type definitions
Nomad = Either[str, str]

# Right Nomad
nomads: _List[str] = ListMonad("Heriot", "Julius", "Lil", "Gabriel", "Benjiman", "Warren", "Ossie", "Alexander", "Conrad", "Benjamin", "Julie", "Katie", "Leona", "Isa", "Caroline", "Sue", "Guadalupe", "Joyce", "George", "Alfreda") # type: ignore
right_nomads: _List[Nomad] = nomads.map(Right) # type: ignore
# print(right_nomads)

# Towns
towns: _List[str] = ListMonad("Topermere", "Bucklepoint", "Ivorgate", "Pillfall", "Terrabarrow", "Cinderedge", "Bellbury", "Belvale", "Neddingstein", "Grimmere", "Galliefell", "Ashmire", "Snellport", "Umberton", "Whealingmourne", "Lillmoor", "Juggeredge", "Rookhaben", "Pitchwall", "Broadport", "Toperhaben", "Rainbury", "Ivorystein", "Belgue", "Decafall", "Pneuburn", "Bellhagen", "Bobbingham", "Slatebourne", "Gatterthain") # type: ignore
# print(towns)

# Visit
def is_in(x: str, y: str) -> bool:
    if not x:
        return True

    idx = y.lower().find(x[0].lower())
    if idx == -1:
        return False

    return is_in(x[1:], y[:idx] + y[idx + 1:])

@curry(2)
def visit(town: str, nomad: str) -> Nomad:
    if is_in(nomad, town):
        return Left(f"{nomad} settled in {town}")
    return Right(nomad)

VisitTownFn = Callable[[str], Nomad]
visit_fns: _List[VisitTownFn] = towns.map(visit) # type: ignore

# Trip
@curry(2)
def trip(fns: _List[VisitTownFn], nomad: Nomad) -> Nomad:
    return reduce(lambda n, v: n.bind(v), fns, nomad)

TripFn = Callable[[Nomad], Nomad]
run_trip: TripFn = trip(visit_fns) # type: ignore

# Lezzgo!
print(right_nomads.map(run_trip))
