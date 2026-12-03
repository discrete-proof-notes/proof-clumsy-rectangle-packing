"""Exact decision at five and an independent cell check for a six-tile packing."""
from itertools import combinations


board_size = 18
positions = [(x, y, w, h) for w, h in ((3, 6), (6, 3))
             for y in range(board_size - h + 1) for x in range(board_size - w + 1)]
witness = [(2, 5, 6, 3), (5, 2, 6, 3), (13, 2, 3, 6),
           (2, 13, 6, 3), (5, 10, 6, 3), (13, 10, 3, 6)]


def cells(rect):
    x, y, w, h = rect
    return {(i, j) for i in range(x, x + w) for j in range(y, y + h)}


def overlap(p, q):
    x, y, w, h = p
    a, b, s, t = q
    return x < a+s and a < x+w and y < b+t and b < y+h


def indices(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


neighbors = [sum(1 << j for j, q in enumerate(positions) if overlap(p, q))
             for p in positions]
order = sorted(range(len(positions)), key=lambda i: neighbors[i].bit_count())


def possible(uncovered, allowed, budget):
    if not uncovered:
        return True
    if budget == 0:
        return False
    candidates = None
    used, disjoint = 0, 0
    for i in order:
        if not uncovered & (1 << i):
            continue
        choices = neighbors[i] & allowed
        if not choices:
            return False
        if candidates is None or choices.bit_count() < candidates.bit_count():
            candidates = choices
        if not used & choices:
            used |= choices
            disjoint += 1
            if disjoint > budget:
                return False
    for j in indices(candidates):
        if possible(uncovered & ~neighbors[j], allowed & ~neighbors[j], budget - 1):
            return True
        allowed &= ~(1 << j)
    return False


if __name__ == "__main__":
    assert len(positions) == 416 and all(r in positions for r in witness)
    blocks = list(map(cells, witness))
    assert all(not a & b for a, b in combinations(blocks, 2))
    occupied = set.union(*blocks)
    assert all(occupied & cells(r) for r in positions)
    full = (1 << len(positions)) - 1
    assert not possible(full, full, 5)
    print("Six verified by cell sets. Five or fewer excluded by exhaustive branching.")
