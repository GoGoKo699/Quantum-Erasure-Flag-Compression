"""Check the finite premises of exact flag storage before the syndrome."""

from itertools import combinations, product
from math import comb


def check_delayed_flag_memory(edges, rays, axes, apex):
    core = tuple(range(apex))
    events = (*core, apex)
    clique = (*axes, apex)

    def adjacent(first, second):
        return tuple(sorted((first, second))) in edges

    assert all(adjacent(event, apex) for event in core)
    assert all(adjacent(*pair) for pair in combinations(clique, 2))
    allowed_axes = {
        event: {axis for axis in axes if not adjacent(event, axis)}
        for event in core
    }
    axis_coordinate = {axis: rays[axis].index(1) for axis in axes}
    for event in core:
        assert allowed_axes[event] == {
            axis for axis in axes if rays[event][axis_coordinate[axis]] != 0
        }
    assert all(min(len(allowed_axes[a]), len(allowed_axes[b])) <= 2
               for a, b in edges if b != apex)
    assert chromatic_number(core, adjacent) == 4
    check_two_blocks(adjacent, events, axes, apex)
    check_packing()


def chromatic_number(core, adjacent):
    neighbors = {event: [other for other in core if adjacent(event, other)]
                 for event in core}
    order = sorted(core, key=lambda event: -len(neighbors[event]))
    colors = {}

    def extend(index, limit):
        if index == len(order):
            return True
        event = order[index]
        blocked = {colors[other] for other in neighbors[event] if other in colors}
        for color in range(limit):
            if color not in blocked:
                colors[event] = color
                if extend(index + 1, limit):
                    return True
                del colors[event]
        return False

    for limit in range(1, len(core) + 1):
        colors.clear()
        if extend(0, limit):
            return limit
    raise AssertionError("Distinct colors must give a proper coloring")


def check_two_blocks(adjacent, events, axes, apex):
    clique = (*axes, apex)

    def conflict(first, second):
        return any(adjacent(a, b) for a, b in zip(first, second))

    def pattern(word):
        return tuple(event == apex for event in word)

    basis = tuple(product(clique, repeat=2))
    assert all(conflict(*pair) for pair in combinations(basis, 2))
    for word in product(events, repeat=2):
        allowed = {anchor for anchor in basis if not conflict(word, anchor)}
        assert allowed
        assert all(pattern(anchor) == pattern(word) for anchor in allowed)

    # Each clique symbol fixed in one position pins that position in every
    # basis word that can support the flag. The other position is one base graph.
    equalities = {anchor: set() for anchor in basis}
    for fixed_position in range(2):
        for fixed_event in clique:
            def word(event):
                return (fixed_event, event) if fixed_position == 0 else (event, fixed_event)

            for first, second in combinations(events, 2):
                assert conflict(word(first), word(second)) == adjacent(first, second)
            for event in events:
                allowed = {anchor for anchor in basis if not conflict(word(event), anchor)}
                assert allowed == {word(anchor) for anchor in clique if not adjacent(event, anchor)}
            for first, second in combinations(axes, 2):
                equalities[word(first)].add(word(second))
                equalities[word(second)].add(word(first))

    components = set()
    for start in basis:
        reached = {start}
        pending = [start]
        while pending:
            new = equalities[pending.pop()] - reached
            reached.update(new)
            pending.extend(new)
        components.add(frozenset(reached))
    sectors = {frozenset(word for word in basis if pattern(word) == sector)
               for sector in product((False, True), repeat=2)}
    assert components == sectors
    assert sorted(map(len, sectors)) == [1, 3, 3, 9]
    print("Two blocks: 16 clique words, eight four-dimensional slices, sectors of size 1, 3, 3, 9")


def check_packing():
    minimum_memory_cases = []
    for blocks in range(1, 9):
        capacity = 3**blocks
        sizes = [3**active for active in range(blocks, -1, -1)
                 for _ in range(comb(blocks, active))]
        assert len(sizes) == 2**blocks
        assert sum(sizes) == 4**blocks
        loads = [0]
        for size in sizes:
            if loads[-1] + size > capacity:
                assert loads[-1] == capacity
                loads.append(0)
            loads[-1] += size
        volume_bound = (4**blocks + capacity - 1) // capacity
        assert len(loads) == volume_bound
        minimum_memory_cases.append((capacity, volume_bound))
    assert minimum_memory_cases[:4] == [(3, 2), (9, 2), (27, 3), (81, 4)]
    print(f"Delayed flag (coherent dimension, classical outcomes), 1–8 blocks: {minimum_memory_cases}")
    for blocks in range(1, 4):
        sizes = [3**active for active in range(blocks, -1, -1)
                 for _ in range(comb(blocks, active))]
        for capacity in range(3**blocks, 4**blocks + 1):
            slot_bounds = []
            for power in range(blocks + 1):
                unit = 3**power
                demand = sum(size // unit for size in sizes if size >= unit)
                supply = capacity // unit
                slot_bounds.append((demand + supply - 1) // supply)
            assert max(slot_bounds) == exhaustive_bin_count(sizes, capacity)


def exhaustive_bin_count(sizes, capacity):
    def fits(index, remaining):
        if index == len(sizes):
            return True
        size = sizes[index]
        tried = set()
        for bin_index, space in enumerate(remaining):
            if space >= size and space not in tried:
                tried.add(space)
                remaining[bin_index] -= size
                if fits(index + 1, remaining):
                    return True
                remaining[bin_index] += size
        return False

    for bins in range(1, len(sizes) + 1):
        if fits(0, [capacity] * bins):
            return bins
    raise AssertionError("Each sector fits in its own bin")
