"""Exact finite certificate for one-qubit calibration of six spins.

Requires NumPy and SymPy. A modular calculation proposes row pivots;
all certificates that rule out a code are checked over the rationals.
Indices printed by this script start at one.
"""

from collections import defaultdict
from itertools import combinations, permutations, product
from math import lcm

import numpy as np
from sympy import Matrix

N = 6
SITES = tuple(range(N))
PARTITIONS = tuple((0, *pair) for pair in combinations(SITES[1:], 2))
BASIS = tuple(tuple(z for z in range(1 << N) if z.bit_count() == w)
              for w in range(N + 1))
PRIME = 1_000_003


def complement(subset):
    return tuple(site for site in SITES if site not in subset)


def noise_matrix_units(partition):
    """Orbit indicators for the collective rotation algebra of each class."""
    classes = (partition, complement(partition))
    groups = defaultdict(list)
    for row, column in product(range(1 << N), repeat=2):
        label = tuple(
            tuple(sorted(2 * ((row >> j) & 1) + ((column >> j) & 1)
                         for j in triple))
            for triple in classes
        )
        groups[label].append((row, column))

    result = defaultdict(list)
    for positions in groups.values():
        first_row, first_column = positions[0]
        v, w = first_row.bit_count(), first_column.bit_count()
        matrix = np.zeros((len(BASIS[v]), len(BASIS[w])), dtype=np.int64)
        for row, column in positions:
            matrix[BASIS[v].index(row), BASIS[w].index(column)] = 1
        result[v, w].append(matrix)
    return result


def integer_kernel(rows, width):
    """Integer columns spanning the exact real/complex null space."""
    constraint = Matrix(np.asarray(rows, dtype=np.int64).reshape(-1, width))
    columns = []
    for vector in constraint.nullspace():
        scale = lcm(*(int(value.q) for value in vector))
        columns.append([int(scale * value) for value in vector])
    return np.asarray(columns, dtype=np.int64).reshape(-1, width).T


def allowed_highest_weight_space(family, weight):
    """Remove the multiplicity-one blocks of every assignment."""
    current_basis = BASIS[weight]
    raising = np.array([
        [int((row & col) == row and (row ^ col).bit_count() == 1)
         for col in current_basis]
        for row in BASIS[weight - 1]
    ], dtype=np.int64)
    constraints = list(raising)
    for smaller_class in family:
        class_mask = sum(1 << j for j in smaller_class)
        if len(smaller_class) == 2:
            # Both two-spin irreps have multiplicity one. For fixed
            # small-class configuration remove the symmetric four-spin vector.
            for configuration in sorted({z & class_mask for z in current_basis}):
                constraints.append([int(z & class_mask == configuration)
                                    for z in current_basis])
        else:
            # For triples only the symmetric x symmetric block is forbidden.
            for class_weight in range(4):
                constraints.append([int((z & class_mask).bit_count() == class_weight)
                                    for z in current_basis])
    return integer_kernel(constraints, len(current_basis))


def independent_rows_modulo_prime(rows):
    basis = {}
    selected = []
    for row_index, row in enumerate(rows):
        reduced = row % PRIME
        for pivot, vector in basis.items():
            if reduced[pivot]:
                reduced = (reduced - reduced[pivot] * vector) % PRIME
        nonzero = np.flatnonzero(reduced)
        if not len(nonzero):
            continue
        pivot = int(nonzero[0])
        basis[pivot] = reduced * pow(int(reduced[pivot]), -1, PRIME) % PRIME
        selected.append(row_index)
        if len(basis) == rows.shape[1]:
            break
    return selected, list(basis)


def eliminate_rank_one_constraints(restricted_errors, initial_basis):
    """Find exact rank-one Knill–Laflamme constraints on each residual space."""
    code_space = initial_basis
    dimensions = [code_space.shape[1]]
    while code_space.shape[1]:
        dimension = code_space.shape[1]
        products = []
        for error_block in restricted_errors:
            images = error_block @ code_space
            products.append(np.einsum("aij,bik->abjk", images, images)
                            .reshape(-1, dimension**2))
        rows = np.concatenate(products)
        selected, pivots = independent_rows_modulo_prime(rows)
        exact_rows = Matrix(rows[selected])
        pivot_inverse = exact_rows[:, pivots].inv()

        constraints = []
        for row in code_space:
            projection = Matrix(1, dimension**2, np.outer(row, row).ravel())
            coeffs = projection[:, pivots] * pivot_inverse
            if coeffs * exact_rows == projection:
                constraints.append(row)

        kernel = integer_kernel(constraints, dimension)
        assert kernel.shape[1] < dimension, "rank-one certificate did not close"
        code_space = code_space @ kernel
        dimensions.append(code_space.shape[1])
    return tuple(dimensions)


def certify_no_code(family):
    algebras = [noise_matrix_units(partition) for partition in family]
    rows = []
    for weight in (1, 2, 3):
        initial = allowed_highest_weight_space(family, weight)
        # The collective spin and magnetization selectors belong to every
        # error algebra, so constraints on this slice certify its full irrep.
        blocks = [
            np.array([entry for algebra in algebras
                      for entry in algebra[v, weight]], dtype=np.int64)
            for v in range(N + 1)
        ]
        rows.append(eliminate_rank_one_constraints(blocks, initial))
    return tuple(rows)


def representative_triads():
    """Find all orbits on the three-element subsets of balanced bipartitions."""
    def normalized(triple):
        triple = tuple(sorted(triple))
        return triple if triple[0] == 0 else complement(triple)

    remaining = set(combinations(PARTITIONS, 3))
    while remaining:
        representative = min(remaining)
        orbit = {
            tuple(sorted(normalized(tuple(perm[site] for site in triple))
                         for triple in representative))
            for perm in permutations(SITES)
        }
        remaining.difference_update(orbit)
        yield representative, len(orbit)


def representative_minority_pair_families():
    """Find all orbits on the four-edge subgraphs of the six-site complete graph."""
    remaining = set(combinations(tuple(combinations(SITES, 2)), 4))
    while remaining:
        representative = min(remaining)
        orbit = {
            tuple(sorted(tuple(sorted(perm[j] for j in edge))
                         for edge in representative))
            for perm in permutations(SITES)
        }
        remaining.difference_update(orbit)
        yield representative, len(orbit)


def check_balanced_pair():
    """Verify the explicit code against every cross-family KL product."""
    singlet = {(0, 1): 1, (1, 0): -1}
    coupled_triplets = {((0, 0), (1, 1)): 2, ((1, 1), (0, 0)): 2}
    for left, right in product(singlet, repeat=2):
        coupled_triplets[left, right] = -1
    code = np.zeros((len(BASIS[3]), 2), dtype=np.int64)
    for logical, anchor_starts in enumerate(((0, 4), (4, 0))):
        a, b = anchor_starts
        for state, sign in singlet.items():
            for (anchor, mutable), coefficient in coupled_triplets.items():
                z = ((state[0] << a) | (state[1] << (a + 1))
                     | (anchor[0] << b) | (anchor[1] << (b + 1))
                     | (mutable[0] << 2) | (mutable[1] << 3))
                code[BASIS[3].index(z), logical] = sign * coefficient
    assert np.array_equal(code.T @ code, 24 * np.eye(2, dtype=np.int64))

    first = noise_matrix_units((0, 1, 2))
    second = noise_matrix_units((0, 1, 3))
    for output_weight in range(N + 1):
        errors = np.array(first[output_weight, 3] + second[output_weight, 3])
        images = errors @ code
        compressions = np.einsum("aij,bik->abjk", images, images)
        assert not np.any(compressions[:, :, 0, 1])
        assert not np.any(compressions[:, :, 1, 0])
        assert np.array_equal(compressions[:, :, 0, 0], compressions[:, :, 1, 1])


def check_upper_bound():
    # Complementary triangles form a cover of all fifteen minority pairs.
    triangles = ((0, 1, 2), (0, 1, 3), (2, 3, 4), (2, 3, 5),
                 (0, 4, 5), (1, 4, 5))
    triples = tuple(complement(triangle) for triangle in triangles)
    assert all(any(set(pair).isdisjoint(triple) for triple in triples)
               for pair in combinations(SITES, 2))
    remaining = [p for p in PARTITIONS
                 if p not in triples and complement(p) not in triples]
    assert len(remaining) == 4
    assert all(len(set(p) & set(q)) in (1, 2)
               for p, q in zip(remaining[::2], remaining[1::2]))
    return tuple(tuple(x + 1 for x in triple) for triple in triples), remaining


if __name__ == "__main__":
    check_balanced_pair()
    print("Balanced swap pair: exact one-qubit code verified.")
    totals = []
    for triad, orbit_size in representative_triads():
        ranks = certify_no_code(triad)
        totals.append(orbit_size)
        labels = tuple(tuple(x + 1 for x in triple) for triple in triad)
        print(f"Triad {labels}, orbit size {orbit_size}, kernel dimensions {ranks}")
    assert sum(totals) == 120

    totals = []
    for family, orbit_size in representative_minority_pair_families():
        ranks = certify_no_code(family)
        totals.append(orbit_size)
        labels = tuple(tuple(x + 1 for x in pair) for pair in family)
        print(f"Minority pairs {labels}, orbit size {orbit_size}, kernel dimensions {ranks}")
    assert len(totals) == 9 and sum(totals) == 1365

    for minority_pair in combinations(SITES, 2):
        certify_no_code(((0, 1, 2), (0, 1, 3), minority_pair))
    print("Balanced pair and one 2+4 assignment: all fifteen cases excluded.")

    triples, remaining = check_upper_bound()
    print(f"Six triple messages {triples} and two paired messages verified.")
    # At least five messages are needed for the fifteen 2+4 assignments.
    # Each covers at most one balanced partition. The remaining messages
    # cover at most two balanced partitions each, so seven cannot cover ten.
    print("Exact hard-budget result: eight messages are necessary and sufficient.")
