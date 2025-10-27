from collections.abc import Iterable
from fractions import Fraction
from math import lcm


def get_lcm_prob_denominators(probs: Iterable[float]) -> int:
    """
    Helper function to compute the LCM of the denominators of the probabilities
    """
    denominators = [Fraction(prob).denominator for prob in probs]
    return lcm(*denominators)
