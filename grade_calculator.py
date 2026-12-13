"""Compute a weighted average out of 20 from a CSV file."""
import argparse
import csv
import math


def weighted_average(rows):
    total = weight_sum = 0.0
    for row in rows:
        grade, weight = float(row['grade']), float(row['weight'])
        if not (math.isfinite(grade) and 0 <= grade <= 20):
            raise ValueError('Grades must be between 0 and 20.')
        if not (math.isfinite(weight) and weight > 0):
            raise ValueError('Weights must be positive and finite.')
        total += grade * weight
        weight_sum += weight
    if not weight_sum:
        raise ValueError('At least one grade is required.')
    if not (math.isfinite(total) and math.isfinite(weight_sum)):
        raise ValueError('Weights are too large.')
    return total / weight_sum


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file', help='CSV with subject,grade,weight columns')
    args = parser.parse_args()
    try:
        with open(args.file, encoding='utf-8-sig', newline='') as file:
            average = weighted_average(csv.DictReader(file))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.error(str(exc))
    print(f'Weighted average: {average:.2f}/20')


if __name__ == '__main__':
    main()
