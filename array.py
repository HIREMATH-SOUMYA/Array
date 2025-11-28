# processor.py

def validate_scores(scores):
    """Ensure scores are numeric and between 0–100."""
    valid = []
    for s in scores:
        if isinstance(s, (int, float)) and 0 <= s <= 100:
            valid.append(s)
        else:
            print(f"Warning: Invalid score ignored -> {s}")
    return valid


def compute_statistics(scores):
    """Return summary statistics."""
    if not scores:
        return None
    return {
        "count": len(scores),
        "min": min(scores),
        "max": max(scores),
        "average": sum(scores) / len(scores)
    }


def score_to_grade(score):
    """Convert a numeric score to a letter grade."""
    if score >= 90: return "A"
    if score >= 80: return "B"
    if score >= 70: return "C"
    if score >= 60: return "D"
    return "F"


def grade_distribution(scores):
    """Return counts of each grade."""
    dist = {"A": 0, "B": 0, "C": 0, "D": 0, "F": 0}
    for s in scores:
        dist[score_to_grade(s)] += 1
    return dist
