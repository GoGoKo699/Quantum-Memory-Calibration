"""Exact finite checks for two-value collective quantum storage.

Run with Python 3 and SymPy 1.14. All checks use rational or Gaussian
rational arithmetic. The rate theorem is proved separately.
"""

from collections import Counter
from functools import lru_cache
from itertools import product

import sympy as sp


PAULIS = (
    sp.SparseMatrix([[0, 1], [1, 0]]),
    sp.SparseMatrix([[0, -sp.I], [sp.I, 0]]),
    sp.SparseMatrix([[1, 0], [0, -1]]),
)
TRIPLET = (
    {(0, 0): 1},
    {(0, 1): 1, (1, 0): 1},
    {(1, 1): 1},
)
SINGLET = {(0, 1): 1, (1, 0): -1}


@lru_cache(maxsize=None)
def pauli(n, site, axis):
    factors = [sp.eye(2)] * n
    factors[site] = PAULIS[axis]
    return sp.SparseMatrix(sp.kronecker_product(*factors))


def axis_sum(n, sites, axis):
    return sum((pauli(n, site, axis) for site in sites), sp.zeros(2**n))


def pair_state(n, pairs, factors):
    state = sp.zeros(2**n, 1)
    for terms in product(*(factor.items() for factor in factors)):
        bits = [0] * n
        for (i, j), ((left, right), _) in zip(pairs, terms, strict=True):
            bits[i], bits[j] = left, right
        index = int("".join(map(str, bits)), 2)
        state[index] += sp.prod(weight for _, weight in terms)
    return state


def triplet_singlet(n, triplet_pairs, singlet_pair):
    pairs = (*triplet_pairs, singlet_pair)
    return (
        pair_state(n, pairs, (TRIPLET[0], TRIPLET[2], SINGLET))
        - pair_state(n, pairs, (TRIPLET[1], TRIPLET[1], SINGLET)) / 2
        + pair_state(n, pairs, (TRIPLET[2], TRIPLET[0], SINGLET))
    )


def four_spin():
    # For (1,1,sqrt(2),sqrt(2)), a pair of integer weights identifies
    # each weighted-Z eigenvalue uniquely.
    weights = Counter(
        (sum(bits[:2]), sum(bits[2:])) for bits in product((0, 1), repeat=4)
    )
    assert max(weights.values()) == 4
    constraints = sp.Matrix.vstack(
        *(axis_sum(4, pair, axis) for pair in ((0, 1), (2, 3)) for axis in (0, 2))
    )
    assert 16 - constraints.rank() == 1
    # Irreducible spin sectors of a pair are the singlet and the triplet,
    # each of multiplicity one.
    print("Four spins: largest Z sector 4, X/Z multiplicity 1.")


def low_spin_projector(sites):
    squared = sum((axis_sum(6, sites, axis) ** 2 for axis in range(3)), sp.zeros(64))
    return (15 * sp.eye(64) - squared) / 12


def orbit(state, split):
    complement = tuple(site for site in range(6) if site not in split)
    difference = [
        (axis_sum(6, split, axis) - axis_sum(6, complement, axis)) / 2
        for axis in range(3)
    ]
    return sp.Matrix.hstack(state, *(operator * state for operator in difference))


def six_spin():
    first, second = (0, 1, 2), (0, 1, 3)
    weights = Counter(
        tuple(sum(bits[site] for site in split) for split in (first, second))
        + (sum(bits),)
        for bits in product((0, 1), repeat=6)
    )
    assert max(weights.values()) == 5
    fixed_left, mobile, fixed_right = (0, 1), (2, 3), (4, 5)
    zero = triplet_singlet(6, (fixed_left, mobile), fixed_right)
    one = triplet_singlet(6, (mobile, fixed_right), fixed_left)
    excluded = pair_state(6, (fixed_left, mobile, fixed_right), (SINGLET,) * 3)
    logical = (zero, one)
    orbits = {}
    projectors = []
    for split in (first, second):
        other = tuple(site for site in range(6) if site not in split)
        low = low_spin_projector(split) * low_spin_projector(other)
        assert low.rank() == 16
        projectors.append(low)
        for label, state in enumerate((*logical, excluded)):
            basis = orbit(state, split)
            norm = (state.H * state)[0]
            assert low * basis == basis
            assert basis.H * basis == norm * sp.eye(4)
            orbits[split, label] = basis
    for left, right in product((first, second), repeat=2):
        assert orbits[left, 0].H * orbits[right, 1] == sp.zeros(4)
    for label, factor in enumerate((sp.Rational(1, 3), sp.Rational(1, 3), -1)):
        a, b = orbits[first, label], orbits[second, label]
        norm = (a[:, 0].H * a[:, 0])[0]
        assert a.H * b == norm * sp.diag(1, factor, factor, factor)
        assert sp.Matrix.hstack(a, b).rank() == (7 if label < 2 else 4)

    shared_constraints = sp.Matrix.vstack(*(sp.eye(64) - p for p in projectors))
    assert 64 - shared_constraints.rank() == 6
    singlet_constraints = sp.Matrix.vstack(
        *(axis_sum(6, tuple(range(6)), axis) for axis in range(3))
    )
    assert 64 - sp.Matrix.vstack(shared_constraints, singlet_constraints).rank() == 3
    print("Six spins: exact common logical-qubit Gram matrices verified.")
    print("Six spins: common low-spin dimensions 6 (all), 3 (singlets).")
    print("Six spins: third singlet fails the mixed-profile triplet overlap.")
    print("Six spins: largest shared Z sector has dimension 5.")


if __name__ == "__main__":
    four_spin()
    six_spin()
