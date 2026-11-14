"""Exact finite checks for the five-point negative-type example."""

from fractions import Fraction
from itertools import combinations, product
import json
from euclidean_checks import run as euclidean_checks


def polynomial_add(*polynomials):
    result = [Fraction(0)] * max(map(len, polynomials))
    for polynomial in polynomials:
        for index, value in enumerate(polynomial):
            result[index] += value
    while len(result) > 1 and result[-1] == 0:
        result.pop()
    return result


def polynomial_multiply(*polynomials):
    result = [Fraction(1)]
    for polynomial in polynomials:
        product = [Fraction(0)] * (len(result) + len(polynomial) - 1)
        for left, first in enumerate(result):
            for right, second in enumerate(polynomial):
                product[left + right] += first * second
        result = polynomial_add(product)
    return result


def polynomial_value(polynomial, argument):
    return sum(value * argument ** index for index, value in enumerate(polynomial))


def family_checks(hamming):
    polynomial_kernel = [[[0] * exponent + [1] for exponent in row] for row in hamming]
    denominator_factor = [-1, 0, -3, 0, -3, 0, 2, 0, 2]
    denominator = polynomial_multiply([1, 1], denominator_factor)
    numerators = [
        polynomial_multiply([1, 1], [-1, 0, -2, 2, -1, 1]),
        polynomial_multiply([1, 1, 1], [-1, 0, -1, 1]),
        polynomial_multiply([1, 0, 1], [-1, 0, -1, 2, 1]),
        [-1, -1, -1, 0, 2, 0, 2],
        polynomial_multiply([-1, 1, -1], [1, 1, 2])
    ]
    for row in polynomial_kernel:
        assert polynomial_add(*(polynomial_multiply(entry, value) for entry, value in zip(row, numerators))) == denominator
    assert denominator_factor == polynomial_add([-1, 0, -2],
        polynomial_multiply([0, 0, 1], [-1, 0, 1], [1, 0, 4, 0, 2]))
    terminal_denominator_factor = [1, 0, 1, 0, 2]
    terminal_denominator = polynomial_multiply([1, 1], terminal_denominator_factor)
    terminal_numerators = [[1, 1, 1, -1], [1, 1, 1], [0], [0], [1, 1, 1]]
    for index in [0, 1, 4]:
        assert polynomial_add(*(polynomial_multiply(entry, value) for entry, value in
                                zip(polynomial_kernel[index], terminal_numerators))) == terminal_denominator
    residual_numerator = polynomial_add(
        *(polynomial_multiply(entry, value) for entry, value in zip(polynomial_kernel[3], terminal_numerators)),
        [-value for value in terminal_denominator])
    assert residual_numerator == polynomial_multiply([-1], [1, -1], [1, -1], [1, 1], [1, 1], [1, 1, 1])
    endpoint = Fraction(19, 20)
    second_positive = polynomial_value([-1, 0, -1, 2, 1], endpoint)
    third_positive = polynomial_value([-1, -1, -1, 0, 2, 0, 2], endpoint)
    derivative_lower = 12 * Fraction(9, 10) ** 5 + 8 * Fraction(9, 10) ** 3 - 3
    assert second_positive > 0 and third_positive > 0 and derivative_lower > 0
    return {'parameter_range': '19/20 <= q < 1',
            'initial_solve_polynomial_identities': 5,
            'terminal_solve_polynomial_identities': 3,
            'marginal_residual_identity': '-(1-q)^2*(1+q)*(1+q+q^2)/(1+q^2+2*q^4)',
            'positive_endpoint_polynomial_values': list(map(str, [second_positive, third_positive])),
            'third_polynomial_derivative_lower_bound': str(derivative_lower),
            'status': 'ALL_CHECKS_OK'}


def solve(matrix, right):
    size = len(matrix)
    rows = [list(map(Fraction, row)) + [Fraction(value)]
            for row, value in zip(matrix, right)]
    for column in range(size):
        pivot = next(index for index in range(column, size) if rows[index][column])
        rows[column], rows[pivot] = rows[pivot], rows[column]
        scale = rows[column][column]
        rows[column] = [value / scale for value in rows[column]]
        for index in range(size):
            if index != column:
                scale = rows[index][column]
                rows[index] = [value - scale * pivot_value
                               for value, pivot_value in zip(rows[index], rows[column])]
    return [row[-1] for row in rows]


def determinant(matrix):
    rows = [list(map(Fraction, row)) for row in matrix]
    value = Fraction(1)
    for column in range(len(rows)):
        pivot = next(index for index in range(column, len(rows)) if rows[index][column])
        if pivot != column:
            rows[column], rows[pivot] = rows[pivot], rows[column]
            value = -value
        scale = rows[column][column]
        value *= scale
        for index in range(column + 1, len(rows)):
            factor = rows[index][column] / scale
            rows[index] = [left - factor * right
                           for left, right in zip(rows[index], rows[column])]
    return value


def multiply(matrix, vector):
    return [sum((left * right for left, right in zip(row, vector)), Fraction(0))
            for row in matrix]


def energy(matrix, vector):
    return sum((left * right for left, right in zip(vector, multiply(matrix, vector))),
               Fraction(0))


def deletion(matrix):
    active = list(range(len(matrix)))
    history = []
    for iteration in range(len(matrix)):
        assert active
        principal = [[matrix[left][right] for right in active] for left in active]
        assert determinant(principal) > 0
        weighting = solve(principal, [1] * len(active))
        extended = [Fraction(0)] * len(matrix)
        for index, value in zip(active, weighting):
            extended[index] = value
        history.append((active[:], extended))
        if all(value >= 0 for value in weighting):
            mass = sum(weighting)
            assert mass > 0
            return history, [value / mass for value in extended]
        active = [index for index, value in zip(active, weighting) if value > 0]
    raise AssertionError('No nonnegative solve')


def main():
    points = [(0, 0, 0, 0, 0), (1, 1, 0, 0, 1), (0, 0, 1, 0, 1),
              (0, 1, 0, 1, 1), (0, 0, 1, 1, 1)]
    hamming = [[sum(left != right for left, right in zip(first, second))
                for second in points] for first in points]
    assert hamming == [[0, 3, 2, 3, 3], [3, 0, 3, 2, 4], [2, 3, 0, 3, 1],
                       [3, 2, 3, 0, 2], [3, 4, 1, 2, 0]]
    for first, second, third in product(range(5), repeat=3):
        assert (hamming[first][second] == 0) == (first == second)
        assert hamming[first][second] == hamming[second][first]
        assert hamming[first][second] <= hamming[first][third] + hamming[third][second]
        assert hamming[first][second] == sum(
            (left - right) ** 2 for left, right in zip(points[first], points[second]))
    scale = Fraction(19, 20)
    similarity = [[scale ** value for value in row] for row in hamming]
    principal_minors = []
    for size in range(1, 6):
        for indices in combinations(range(5), size):
            minor = determinant([[similarity[left][right] for right in indices]
                                 for left in indices])
            assert minor > 0
            principal_minors.append({'indices': list(indices), 'determinant': str(minor)})
    history, probability = deletion(similarity)
    initial = [Fraction(value, 558104619267) for value in
               [188194292000, 254397360000, -101751788000, -21051416000, 305206400000]]
    terminal = [Fraction(value, 11018319) for value in [3192200, 4564000, 0, 0, 4564000]]
    assert history == [([0, 1, 2, 3, 4], initial), ([0, 1, 4], terminal)]
    assert multiply(similarity, initial) == [1] * 5
    assert all(multiply(similarity, terminal)[index] == 1 for index in [0, 1, 4])
    assert probability == [Fraction(value, 61601) for value in [15961, 22820, 0, 0, 22820]]
    objective = energy(similarity, probability)
    marginal = multiply(similarity, probability)[3]
    deficit = objective - marginal
    assert objective == Fraction(11018319, 12320200)
    assert deficit == Fraction(1735461, 492808000) > 0
    epsilon = Fraction(1, 1000)
    competitor = [(1 - epsilon) * value + (epsilon if index == 3 else 0)
                  for index, value in enumerate(probability)]
    assert competitor == [Fraction(value, 61601000) for value in
                          [15945039, 22797180, 0, 61601, 22797180]]
    assert sum(competitor) == 1 and min(competitor) >= 0
    gap = objective - energy(similarity, competitor)
    assert gap == 2 * epsilon * deficit - epsilon ** 2 * (1 - objective + 2 * deficit)
    assert gap == Fraction(1707687919, 246404000000000) > 0
    optimal_support = [0, 1, 3, 4]
    optimal_weight = solve([[similarity[left][right] for right in optimal_support]
                            for left in optimal_support], [1] * 4)
    optimal = [Fraction(0) for _ in range(5)]
    for index, value in zip(optimal_support, optimal_weight):
        optimal[index] = value / sum(optimal_weight)
    assert optimal == [Fraction(value, 1290598) for value in [333299, 456400, 0, 44499, 456400]]
    optimal_energy = energy(similarity, optimal)
    assert optimal_energy == Fraction(9232505841, 10324784000)
    residuals = [value - optimal_energy for value in multiply(similarity, optimal)]
    assert residuals == [0, 0, Fraction(3910959, 516239200), 0, 0]
    zero_history, zero_probability = deletion(hamming)
    assert zero_probability == [Fraction(1, 4), Fraction(3, 8), 0, 0, Fraction(3, 8)]
    assert multiply(hamming, zero_probability) == [Fraction(9, 4), Fraction(9, 4), 2, Fraction(9, 4), Fraction(9, 4)]
    star_hamming = [[0 if left == right else 1 if left == 0 or right == 0 else 2
                     for right in range(5)] for left in range(5)]
    star = [[scale ** value for value in row] for row in star_hamming]
    star_history, star_probability = deletion(star)
    assert [active for active, weighting in star_history] == [[0, 1, 2, 3, 4], [1, 2, 3, 4]]
    assert star_probability == [0] + [Fraction(1, 4)] * 4
    assert all(value >= energy(star, star_probability)
               for value in multiply(star, star_probability))
    result = {
        'schema_version': 1,
        'problem_ids': ['bouafia-diversity-negative-type'],
        'arithmetic': 'exact rational',
        'metric_and_squared_embedding_identities': 'all 125 index triples checked',
        'principal_minors': principal_minors,
        'active_sets': [active for active, weighting in history],
        'initial_weighting': list(map(str, initial)),
        'terminal_weighting': list(map(str, terminal)),
        'output_probability': list(map(str, probability)),
        'energy': str(objective),
        'marginal_at_3': str(marginal),
        'marginal_deficit_at_3': str(deficit),
        'competitor': list(map(str, competitor)),
        'strict_energy_decrease': str(gap),
        'unique_optimizer': list(map(str, optimal)),
        'optimal_energy': str(optimal_energy),
        'optimal_marginal_residuals': list(map(str, residuals)),
        'hamming_scale_family': family_checks(hamming),
        'scale_zero_hamming_probability': list(map(str, zero_probability)),
        'scale_zero_hamming_active_sets': [active for active, weighting in zero_history],
        'eight_point_euclidean_example': euclidean_checks(),
        'weighted_star_control': 'correct nonnegative output and optimality inequalities',
        'status': 'ALL_CHECKS_OK',
    }
    print(json.dumps(result, indent=2) + '\n', end='')


if __name__ == '__main__':
    main()
