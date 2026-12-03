def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float using pure math.
    """
    s = 0
    for x, y in zip(a, b):
        s = s + x * y
    s1=0
    s2=0
    for x in a :
        s1 = s1 + x ** 2
    for y in b:
        s2 = s2 + y ** 2
        
    norm_a = s1 ** 0.5
    norm_b = s2 ** 0.5

    if norm_a == 0 or norm_b == 0:
        return 0.0

    return float(s / (norm_a * norm_b))
    