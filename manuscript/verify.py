import hashlib
from fractions import Fraction
from itertools import combinations, product
import json
from math import prod


def inner(first, second):
    return sum(left * right for left, right in zip(first, second))


def tensor(first, second):
    return tuple(left * right for left in first for right in second)


def outer(vector):
    return tuple(tuple(left * right for right in vector) for left in vector)


def add_matrices(matrices):
    return tuple(tuple(sum(matrix[row][column] for matrix in matrices)
                       for column in range(16)) for row in range(16))


def multiply(first, second):
    return tuple(tuple(sum(first[row][index] * second[index][column]
                           for index in range(16))
                       for column in range(16)) for row in range(16))


def trace(matrix):
    return sum(matrix[index][index] for index in range(16))


walsh = tuple(tuple(Fraction(entry, 2) for entry in row) for row in
              [(1, 1, 1, 1), (1, -1, 1, -1),
               (1, 1, -1, -1), (1, -1, -1, 1)])
assert all(inner(walsh[first], walsh[second]) == int(first == second)
           for first in range(4) for second in range(4))
pair_vectors = {(first, second): tensor(walsh[first], walsh[second])
                for first, second in product(range(4), repeat=2)}
memory_records = {}
states = {}
laws = {}
for weight in (1, 2):
    vectors = []
    records = []
    for support in combinations(range(4), weight):
        address = tuple(Fraction(-1 if index in support else 1, 2)
                        for index in range(4))
        assert inner(address, address) == 1
        pair = tensor(address, address)
        vectors.append(pair)
        probabilities = {labels: inner(pair, vector) ** 2
                         for labels, vector in pair_vectors.items()}
        assert sum(probabilities.values()) == 1
        records.append({'support': list(support),
                        'single_walsh_amplitudes': [str(inner(address, row))
                                                   for row in walsh],
                        'pair_probabilities': {f'{labels[0]},{labels[1]}': str(value)
                                               for labels, value in probabilities.items()}})
    summed = add_matrices([outer(vector) for vector in vectors])
    state = tuple(tuple(value / len(vectors) for value in row) for row in summed)
    states[weight] = state
    assert trace(state) == 1
    laws[weight] = {labels: inner(vector, tuple(inner(row, vector) for row in state))
                    for labels, vector in pair_vectors.items()}
    memory_records[str(weight)] = records
assert all(value == Fraction(1, 16) for value in laws[1].values())
assert all(value == (Fraction(1, 3) if first == second and first != 0 else 0)
           for (first, second), value in laws[2].items())
reject = add_matrices([outer(pair_vectors[(label, label)]) for label in (1, 2, 3)])
assert multiply(reject, reject) == reject
assert all(reject[row][column] == reject[column][row]
           for row in range(16) for column in range(16))
assert states[2] == tuple(tuple(value / 3 for value in row) for row in reject)
assert trace(multiply(states[1], reject)) == Fraction(3, 16)
assert trace(multiply(states[2], reject)) == 1
walsh_success = (1 - trace(multiply(states[1], reject))
                 + trace(multiply(states[2], reject))) / 2
count_laws = {weight: [sum(value for (first, second), value in laws[weight].items()
                           if int(first == 0) + int(second == 0) == count)
                        for count in range(3)] for weight in (1, 2)}
assert count_laws[1] == [Fraction(9, 16), Fraction(3, 8), Fraction(1, 16)]
assert count_laws[2] == [1, 0, 0]
rule_results = []
for rule in product((0, 1), repeat=3):
    success = sum(Fraction(1, 2) *
                  (rule[count] * count_laws[1][count]
                   + (1 - rule[count]) * count_laws[2][count]) for count in range(3))
    rule_results.append({'accept_weight_one_at_counts': list(rule),
                         'success': str(success)})
best_count = max(Fraction(record['success']) for record in rule_results)
assert best_count == Fraction(23, 32)
assert walsh_success == Fraction(29, 32)
assert walsh_success - best_count == Fraction(3, 16)
single_laws = {weight: [tuple(Fraction(amplitude) ** 2
                             for amplitude in record['single_walsh_amplitudes'])
                        for record in memory_records[str(weight)]]
               for weight in (1, 2)}
general_copy_checks = []
for copies in range(1, 65):
    class_counts = {}
    for weight in (1, 2):
        accumulated = [Fraction(0)] * (copies + 1)
        for probabilities in single_laws[weight]:
            distribution = [Fraction(1)]
            plus_probability = probabilities[0]
            for step in range(copies):
                next_distribution = [Fraction(0)] * (len(distribution) + 1)
                for count, probability in enumerate(distribution):
                    next_distribution[count] += probability * (1 - plus_probability)
                    next_distribution[count + 1] += probability * plus_probability
                distribution = next_distribution
            for count, probability in enumerate(distribution):
                accumulated[count] += probability / len(single_laws[weight])
        assert sum(accumulated) == 1
        class_counts[weight] = accumulated
    count_error = sum(min(first, second) for first, second in
                      zip(class_counts[1], class_counts[2])) / 2
    assert count_error == Fraction(1, 2) * Fraction(3, 4) ** copies
    assert class_counts[2] == [Fraction(1)] + [Fraction(0)] * copies
    assert class_counts[1][0] < class_counts[2][0]
    assert all(probability > 0 for probability in class_counts[1][1:])
    walsh_weight_two_probabilities = {
        weight: sum(sum(probabilities[label] ** copies for label in (1, 2, 3))
                    for probabilities in single_laws[weight]) / len(single_laws[weight])
        for weight in (1, 2)}
    walsh_error = (walsh_weight_two_probabilities[1]
                   + 1 - walsh_weight_two_probabilities[2]) / 2
    assert walsh_error == Fraction(3, 2) * Fraction(1, 4) ** copies
    overlaps = [abs(Fraction(record['single_walsh_amplitudes'][label])) ** copies
                for record in memory_records['1'] for label in (1, 2, 3)]
    assert len(overlaps) == 12
    assert set(overlaps) == {Fraction(1, 2) ** copies}
    fidelity_lower_bound = sum(overlaps) / 12
    universal_error_lower_bound = fidelity_lower_bound ** 2 / 4
    assert universal_error_lower_bound == Fraction(1, 4) ** (copies + 1)
    assert universal_error_lower_bound <= walsh_error <= count_error
    assert count_error / walsh_error == 3 ** (copies - 1)
    assert all(3 * Fraction(1, 12) == Fraction(1, 4) for address in range(4))
    assert all(4 * Fraction(1, 12) == Fraction(1, 3) for label in (1, 2, 3))
    if copies >= 2:
        assert walsh_error < count_error
    general_copy_checks.append({
        'copies': copies, 'count_error': str(count_error), 'walsh_error': str(walsh_error),
        'root_fidelity_lower_bound': str(fidelity_lower_bound),
        'every_measurement_error_lower_bound': str(universal_error_lower_bound),
        'count_to_walsh_error_ratio': str(count_error / walsh_error)})
word_enumeration = []
for copies in range(1, 7):
    class_word_laws = {}
    for weight in (1, 2):
        word_law = {}
        for labels in product(range(4), repeat=copies):
            probability = sum(prod(probabilities[label] for label in labels)
                              for probabilities in single_laws[weight]) / len(single_laws[weight])
            word_law[labels] = probability
        assert sum(word_law.values()) == 1
        class_word_laws[weight] = word_law
    word_optimal_error = sum(min(class_word_laws[1][labels], class_word_laws[2][labels])
                             for labels in class_word_laws[1]) / 2
    rule_error = sum((class_word_laws[1][labels] if len(set(labels)) == 1 and labels[0] != 0
                      else class_word_laws[2][labels]) for labels in class_word_laws[1]) / 2
    assert word_optimal_error == rule_error == Fraction(3, 2) * Fraction(1, 4) ** copies
    word_enumeration.append({'copies': copies, 'words_per_class': 4 ** copies,
                             'optimal_error_after_walsh_measurement': str(word_optimal_error)})
result = {
    'method': 'Python standard-library Fraction; exhaustive exact rational arithmetic',
    'parameters': {'addresses': 4, 'copies': 2, 'weights': [1, 2], 'priors': ['1/2', '1/2']},
    'fixed_memory': True,
    'memory_count': {weight: len(records) for weight, records in memory_records.items()},
    'memories': memory_records,
    'count_laws': {str(weight): [str(value) for value in law]
                   for weight, law in count_laws.items()},
    'deterministic_count_rules': rule_results,
    'best_count_success': str(best_count),
    'product_walsh_success': str(walsh_success),
    'strict_gap': str(walsh_success - best_count),
    'projector_and_normalization_checks': 'passed',
    'randomization_scope': 'affine success on the cube [0,1]^3; maximum at a tested vertex',
    'optimal_collective_success': 'not computed or claimed',
    'general_copy_exact_checks': general_copy_checks,
    'exhaustive_walsh_word_checks': word_enumeration,
    'all_copy_proof_scope': 'Proposition 2 proves all integer t>=2; finite checker tests t=1..64, not an all-t certificate',
    'optimal_collective_error_exponent': 'ln(4), by the written fidelity converse and Walsh achievability',
    'count_error_exponent': 'ln(4/3), equal to the source xi_cl in this instance',
    'density_matrix_sha256': {
        str(weight): hashlib.sha256(json.dumps([[str(value) for value in row] for row in state],
                                               separators=(',', ':')).encode()).hexdigest()
        for weight, state in states.items()}
}
print(json.dumps(result, indent=2, sort_keys=True))
