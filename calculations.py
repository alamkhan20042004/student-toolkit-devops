import math


def number(value, label):
    try:
        result = float(value)
    except (TypeError, ValueError):
        raise ValueError(f'{label} must be a number.') from None
    if not math.isfinite(result):
        raise ValueError(f'{label} must be finite.')
    return result


def gpa(credits, grades):
    if not credits or len(credits) != len(grades):
        raise ValueError('Enter matching credit hours and grade points.')
    pairs = [(number(c, 'Credits'), number(g, 'Grade points')) for c, g in zip(credits, grades)]
    if any(not 0 < c <= 10 or not 0 <= g <= 4 for c, g in pairs):
        raise ValueError('Credits must be above 0 and at most 10; grade points must be 0–4.')
    return sum(c*g for c, g in pairs) / sum(c for c, _ in pairs)


def percentage(achieved, total):
    a, t = number(achieved, 'Achieved'), number(total, 'Total')
    if not 0 < t or not 0 <= a <= t:
        raise ValueError('Total must be positive and achieved must be between 0 and total.')
    return a / t * 100
