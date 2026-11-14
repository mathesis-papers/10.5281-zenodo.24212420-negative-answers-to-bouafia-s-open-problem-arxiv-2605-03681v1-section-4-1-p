"""Rational outward bounds for an eight-point Euclidean example."""

from fractions import Fraction
from math import isqrt


class Interval:
    scale = 2 ** 160

    def __init__(self, lower, upper=None):
        if upper is None:
            value = Fraction(lower)
            self.lower = value.numerator * self.scale // value.denominator
            self.upper = -((-value.numerator * self.scale) // value.denominator)
        else:
            self.lower, self.upper = lower, upper
        assert self.lower <= self.upper

    def __add__(self, other):
        other = as_interval(other)
        return Interval(self.lower + other.lower, self.upper + other.upper)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.upper, -self.lower)

    def __sub__(self, other):
        return self + -as_interval(other)

    def __rsub__(self, other):
        return as_interval(other) + -self

    def __mul__(self, other):
        other = as_interval(other)
        products = [left * right for left in (self.lower, self.upper)
                    for right in (other.lower, other.upper)]
        return Interval(min(products) // self.scale,
                        -((-max(products)) // self.scale))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = as_interval(other)
        assert other.upper < 0 or other.lower > 0
        quotients = [Fraction(left * self.scale, right)
                     for left in (self.lower, self.upper)
                     for right in (other.lower, other.upper)]
        lower, upper = min(quotients), max(quotients)
        return Interval(lower.numerator // lower.denominator,
                        -((-upper.numerator) // upper.denominator))

    def positive(self):
        return self.lower > 0

    def negative(self):
        return self.upper < 0

    def contained_in(self, lower, upper):
        assert Fraction(self.lower, self.scale) > Fraction(lower)
        assert Fraction(self.upper, self.scale) < Fraction(upper)
        return [str(lower), str(upper)]


def as_interval(value):
    return value if isinstance(value, Interval) else Interval(value)


def square_root(integer):
    lower = isqrt(integer * Interval.scale ** 2)
    return Interval(lower, lower if lower ** 2 == integer * Interval.scale ** 2 else lower + 1)


def exponential_negative(value):
    assert value.lower >= 0 and value.upper < Interval.scale

    def partial(argument, degree):
        total, term = Fraction(1), Fraction(1)
        for index in range(1, degree + 1):
            term *= -argument / index
            total += term
        return total

    lower = partial(Fraction(value.upper, value.scale), 21)
    upper = partial(Fraction(value.lower, value.scale), 20)
    return Interval(Interval(lower).lower, Interval(upper).upper)


def interval_solve(matrix, right):
    rows = [[as_interval(value) for value in row] + [as_interval(target)]
            for row, target in zip(matrix, right)]
    size = len(rows)
    for column in range(size):
        pivot = next(index for index in range(column, size)
                     if rows[index][column].positive() or rows[index][column].negative())
        rows[column], rows[pivot] = rows[pivot], rows[column]
        for index in range(column + 1, size):
            multiplier = rows[index][column] / rows[column][column]
            for position in range(column + 1, size + 1):
                rows[index][position] -= multiplier * rows[column][position]
            rows[index][column] = Interval(0)
    solution = [Interval(0) for _ in range(size)]
    for index in reversed(range(size)):
        solution[index] = (rows[index][-1] - sum(rows[index][position] * solution[position]
                                               for position in range(index + 1, size))) / rows[index][index]
    return solution


def positive_definite_pivots(matrix):
    rows = [[as_interval(value) for value in row] for row in matrix]
    pivots = []
    for column in range(len(rows)):
        pivot = rows[column][column]
        assert pivot.positive()
        pivots.append(pivot)
        for left in range(column + 1, len(rows)):
            for right in range(left, len(rows)):
                value = rows[left][right] - rows[left][column] * rows[column][right] / pivot
                rows[left][right] = value
                rows[right][left] = value
    return pivots


def product(matrix, vector):
    return [sum(entry * value for entry, value in zip(row, vector)) for row in matrix]


def energy(matrix, vector):
    return sum(left * right for left, right in zip(vector, product(matrix, vector)))


def stationary(matrix, active):
    restricted = [[matrix[left][right] for right in active] for left in active]
    bordered = [row + [Interval(-1)] for row in restricted]
    bordered.append([Interval(1) for _ in active] + [Interval(0)])
    answer = interval_solve(bordered, [0] * len(active) + [1])
    probability = [Interval(0) for _ in matrix]
    for index, value in zip(active, answer[:-1]):
        probability[index] = value
    return probability, answer[-1]


def run():
    points = [(-1,-1,1,2),(1,0,2,1),(-2,0,1,1),(-2,0,2,-3),
              (1,-2,-2,-1),(-1,0,-2,0),(0,1,0,1),(-1,-2,1,0)]
    squared = [[sum((first - second) ** 2 for first, second in zip(left, right))
                for right in points] for left in points]
    distance = [[square_root(value) for value in row] for row in squared]
    conditional = [[distance[left][7] + distance[7][right] - distance[left][right]
                    for right in range(7)] for left in range(7)]
    negative_type_pivots = positive_definite_pivots(conditional)
    initial_limit, initial_value = stationary(distance, list(range(8)))
    terminal_limit, terminal_value = stationary(distance, list(range(6)))
    assert all(value.positive() for value in initial_limit[:6])
    assert all(value.negative() for value in initial_limit[6:])
    assert all(value.positive() for value in terminal_limit[:6])
    limit_margin = product(distance, terminal_limit)[6] - terminal_value
    limit_margin_bounds = limit_margin.contained_in('0.03024', '0.03025')
    scale = Fraction(1, 1000)
    kernel = [[exponential_negative(scale * value) for value in row] for row in distance]
    kernel_pivots = positive_definite_pivots(kernel)
    initial_weight = interval_solve(kernel, [1] * 8)
    active = [index for index, value in enumerate(initial_weight) if value.positive()]
    assert active == list(range(6)) and all(value.negative() for value in initial_weight[6:])
    terminal_weight = interval_solve([[kernel[left][right] for right in active] for left in active], [1] * 6)
    assert all(value.positive() for value in terminal_weight)
    mass = sum(terminal_weight)
    assert mass.positive()
    probability = [value / mass for value in terminal_weight] + [Interval(0), Interval(0)]
    objective = energy(kernel, probability)
    margin = objective - product(kernel, probability)[6]
    epsilon = Fraction(1, 1000)
    competitor = [(1 - epsilon) * value + (epsilon if index == 6 else 0)
                  for index, value in enumerate(probability)]
    gap = objective - energy(kernel, competitor)
    initial_bounds = [value.contained_in(lower, upper) for value, lower, upper in zip(
        initial_weight,
        ['0.18','0.17','0.03','0.32','0.27','0.10','-0.003','-0.105'],
        ['0.20','0.19','0.04','0.34','0.29','0.12','-0.001','-0.100'])]
    terminal_bounds = [value.contained_in(lower, upper) for value, lower, upper in zip(
        terminal_weight,
        ['0.15','0.16','0.01','0.30','0.25','0.10'],
        ['0.16','0.18','0.02','0.32','0.26','0.12'])]
    return {
        'arithmetic': '160-bit fixed dyadic outward intervals; integer-only operations',
        'points_before_scaling': points,
        'scale': str(scale),
        'square_root_bounds': 'isqrt(N * 2^320), enclosed at denominator 2^160',
        'exponential_bounds': 'alternating Taylor sums of degrees 21 and 20 at interval endpoints',
        'conditional_negative_type': 'seven positive Schur pivots of D_i7 + D_7j - D_ij',
        'negative_type_pivots_positive': len(negative_type_pivots),
        'similarity_positive_definite': 'eight positive Schur pivots; every principal submatrix positive definite',
        'similarity_pivots_positive': len(kernel_pivots),
        'active_sets': [list(range(8)), active],
        'initial_weight_bounds': initial_bounds,
        'terminal_weight_bounds': terminal_bounds,
        'terminal_mass_bounds': mass.contained_in('1.003','1.005'),
        'energy_bounds': objective.contained_in('0.996','0.997'),
        'marginal_deficit_at_6_bounds': margin.contained_in('0.00003082','0.00003084'),
        'competitor_mass_at_6': str(epsilon),
        'strict_energy_decrease_bounds': gap.contained_in('0.000000057','0.000000059'),
        'scale_zero_initial_probability_bounds': [value.contained_in(lower, upper) for value, lower, upper in zip(
            initial_limit, ['0.18','0.17','0.03','0.32','0.27','0.10','-0.003','-0.105'],
            ['0.20','0.19','0.04','0.34','0.29','0.12','-0.001','-0.100'])],
        'scale_zero_objective_bounds': terminal_value.contained_in('3.7026','3.7027'),
        'scale_zero_violating_marginal_bounds': limit_margin_bounds,
        'status': 'ALL_CHECKS_OK'
    }
