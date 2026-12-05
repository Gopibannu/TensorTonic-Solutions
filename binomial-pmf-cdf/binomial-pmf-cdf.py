import math
def factorial(val):
    prod = 1
    for i in range(1,val+1):
        prod = prod * i
    return prod
def binomial_pmf_cdf(n: int, p: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """
    total= 0
    pmf = 0
    n_fact = factorial(n)
    k_fact = factorial(k)
    n_m_fact = factorial(n-k)
    pmf = (n_fact/(k_fact * n_m_fact)) * ((p)**k)*((1-p)**(n-k))
    cdf = 0
    for i in range(k+1):
        cdf = cdf + (n_fact / (factorial(i) * factorial(n - i))) * (p ** i) * ((1 - p) ** (n - i))
    return {"pmf":pmf, "cdf":cdf}
    