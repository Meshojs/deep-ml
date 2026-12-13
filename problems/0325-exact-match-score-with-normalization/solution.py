import string

def exact_match_score(predictions: list[str], references: list[str]) -> float:
    """
    Calculate the exact match score between predictions and references.

    Args:
        predictions: List of predicted strings
        references: List of reference (ground truth) strings

    Returns:
        Exact match score as a float between 0 and 1
    """
    # Your code here

    if len(predictions) == 0 and len(references) == 0:
        return 0.0

    score = 0
    clean = []
    for pred in predictions:
        z = pred.translate(str.maketrans("", "", string.punctuation))
        clean.append(z.lower().lstrip().rstrip())

    f = []

    for c in clean:
        z = " ".join(c.split())
        f.append(z)

    for y_hat, y in zip(f,references):
        if y_hat.lower() == y.lower():
            score+=1

    return score / len(predictions)
