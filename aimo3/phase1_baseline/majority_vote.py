"""
Majority voting for ensemble predictions.
"""

from collections import Counter

def majority_vote(answers):
    """Return the most common answer."""
    if not answers:
        return None
    count = Counter(answers)
    return count.most_common(1)[0][0]

def weighted_vote(answers, weights=None):
    """Weighted voting."""
    if weights is None:
        weights = [1] * len(answers)
    weighted_counts = {}
    for ans, w in zip(answers, weights):
        weighted_counts[ans] = weighted_counts.get(ans, 0) + w
    return max(weighted_counts, key=weighted_counts.get)