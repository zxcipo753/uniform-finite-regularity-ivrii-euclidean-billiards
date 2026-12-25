from fractions import Fraction as Rational
from itertools import combinations_with_replacement, product


if not __debug__:
    raise RuntimeError('Run without -O so the exact checks are active.')


def powers(curvature):
    position, angle = (1, 0), (0, 1)
    for step in range(1, 13):
        position = tuple(pos + vel for pos, vel in zip(position, angle))
        angle = tuple(vel - 2 * curvature * pos for pos, vel in zip(position, angle))
        yield step, (position, angle)


pole = Rational(1, 2)
curvatures = tuple(coefficient / (4 * pole) for coefficient in (2, 1))
assert 2 * pole == 1 and curvatures == (1, Rational(1, 2))
first, second = (dict(powers(value)) for value in curvatures)
assert first[2] == second[3] == ((-1, 0), (0, -1))
assert first[12] == second[12] == ((1, 0), (0, 1))
assert (first[2][0][1], second[2][0][1]) == (0, 1)
print('M1^2 = Mhalf^3 = -I; both powers 12 = I; B02 = diag(0,1)')
assert (first[2][1][1], second[2][1][1]) == (-1, -1)
print('Focal polynomial at the two-flight control: (-t)(1-t)')


def pullback_rank(slopes):
    exponents = list(product(range(4), repeat=2))
    exponents = [pair for pair in exponents if sum(pair) == 3]
    pivots = {}
    for slope in slopes:
        for left, right in exponents:
            column = [int((left, right) == pair) * slope ** degree
                      for pair in exponents for degree in range(4)]
            for index, value in enumerate(column):
                if not value:
                    continue
                if index not in pivots:
                    pivots[index] = [Rational(item, value) for item in column]
                    break
                column[:] = [item - value * base for item, base in zip(column, pivots[index])]
    return len(pivots)


distinct = (0, 1, -1, Rational(1, 2))
repeated = (0, 1, -1, 1)
assert pullback_rank(distinct) == 16 and pullback_rank(repeated) == 12
print('m=2, r=3, four slopes: rank 16 distinct, 12 repeated')


def indices(dimension, order):
    if dimension == 1:
        yield (order,)
        return
    for head in range(order + 1):
        for tail in indices(dimension - 1, order - head):
            yield (head,) + tail


def dominates(upper, lower):
    return all(top >= base for top, base in zip(upper, lower))


def step(index, axis, amount):
    return tuple(value + amount * (axis == pos) for pos, value in enumerate(index))


def check_layer(dimension, cutoff):
    height = max(2, dimension) * cutoff
    leaders = [index for degree in range(3, cutoff + 1) for index in indices(dimension, degree)]
    trials = 0
    for target in indices(dimension, height + 1):
        axis = target.index(max(target))
        assert target[axis] > cutoff
        advanced = step(target, axis, 1)
        for leader in leaders:
            assert dominates(target, leader) == dominates(advanced, leader)
        included = [leader for leader in leaders if dominates(target, leader)]
        for left, right in combinations_with_replacement(included, 2):
            joint = tuple(max(one, two) for one, two in zip(left, right))
            assert sum(joint) <= height
            bridge = next(pos for pos in range(dimension) if target[pos] > joint[pos])
            for leader in (left, right):
                for pos in range(dimension):
                    predecessor = step(target, pos, -1)
                    if pos != bridge and dominates(predecessor, leader):
                        assert dominates(step(predecessor, bridge, -1), leader)
            trials += 1
    return trials


for dimension in (1, 2, 3):
    print(f'm={dimension}, cutoff=4: {check_layer(dimension, 4)} leader-pair checks passed')


def block_test():
    """All degree-four leader sets and all later sets consistent with closure."""
    def subsets(n):
        for mask in range(1 << n):
            yield frozenset(i for i in range(n) if mask & (1 << i))

    def check_cone(sites, degree):
        if not sites:
            return
        left, right = min(sites), max(sites)
        assert len(sites) == right - left + 1
        for t in range(1, 7):
            current = set(range(left, right + t + 1))
            previous = set(range(left, right + t))
            for x in range(degree + t + 1):
                if x not in current:
                    successor = x if x < left else x + 1
                    assert not left <= successor <= right + t + 1
                elif t >= 2 and x - 1 in previous and x in previous:
                    assert left <= x - 1 <= right + t - 2

    first = list(subsets(5))
    for sites in first:
        if len(sites) <= 1:
            check_cone(sites, 4)
    frontier = {s for s in first if len(s) >= 2}
    stopped = 0
    for degree in range(4, 7):
        further = set()
        options = list(subsets(degree + 2))
        for sites in frontier:
            shadow = sites | {x + 1 for x in sites}
            for later in options:
                if not shadow <= later:
                    continue
                if len(later) == len(sites) + 1:
                    assert later == shadow
                    check_cone(sites, degree)
                    stopped += 1
                else:
                    assert len(later) >= len(sites) + 2
                    further.add(later)
        frontier = further
    assert frontier == {frozenset(range(8))}
    check_cone(next(iter(frontier)), 7)
    return stopped


print('Two graph variables:', block_test(),
      'distinct stopping transitions at 4-6; remaining layer 7 full')
