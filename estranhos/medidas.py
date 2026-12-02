"""As medidas do README: contagens, primitivos e suas formas, restos por 6, abundancias."""

from collections import Counter
from functools import lru_cache

from .nucleo import Varredura


@lru_cache(maxsize=None)
def varredura(n):
    return Varredura(n)


def por_faixa(n):
    """{10^k: (abundantes, estranhos, primitivos)} ate n, de 10^2 em diante."""
    v = varredura(n)
    prim = set(v.primitivos())
    out = {}
    x = 100
    while x <= n:
        ab = sum(1 for m in range(2, x + 1) if v.soma[m] > m)
        est = sum(1 for w in v.estranhos if w <= x)
        pr = sum(1 for w in prim if w <= x)
        out[x] = (ab, est, pr)
        x *= 10
    return out


def fatoracao(n):
    f = Counter()
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] += 1
            n //= d
        d += 1
    if n > 1:
        f[n] += 1
    return f


def formas(n):
    """Quantos primitivos tem cada forma: (expoente do 2, quantos primos impares distintos, todos simples?)."""
    c = Counter()
    for w in varredura(n).primitivos():
        f = fatoracao(w)
        impares = [p for p in f if p > 2]
        c[(f[2], len(impares), all(f[p] == 1 for p in impares))] += 1
    return dict(c)


def forma_2k_p_q(n):
    """Quantos primitivos sao 2^k p q, com p e q primos impares distintos."""
    return sum(q for (k, i, simples), q in formas(n).items() if i == 2 and simples)


def restos_por_6(n):
    return dict(sorted(Counter(w % 6 for w in varredura(n).estranhos).items()))


def abundancias(n):
    """(menor, maior) abundancia s(w) - w entre os estranhos, e quem tem a menor."""
    v = varredura(n)
    ab = [(v.soma[w] - w, w) for w in v.estranhos]
    return min(ab), max(ab)


def custo(n):
    """(abundantes, herdados, testados) ate n."""
    v = varredura(n)
    return v.abundantes, v.herdados, v.testados
