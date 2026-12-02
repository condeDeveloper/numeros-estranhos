"""Numeros estranhos: abundantes que NAO sao soma de alguns dos seus divisores.

Um numero e abundante quando a soma dos divisores proprios passa dele (12: 1 +
2 + 3 + 4 + 6 = 16). E semiperfeito quando ALGUNS desses divisores somam
exatamente ele (12 = 2 + 4 + 6). Quase todo abundante e semiperfeito. Os que
nao sao chamam-se estranhos (weird, Benkoski, 1972): o menor e 70.

Duas ideias deixam a varredura rapida:

1. O complemento. Se os divisores proprios somam s > n, escolher alguns que
   somem n e o mesmo que escolher os OUTROS, que somam s - n. A soma-alvo vira
   a abundancia s - n, quase sempre muito menor que n, e a soma de
   subconjuntos cabe num inteiro de poucos bits (um bit por soma possivel).

2. A heranca. Todo multiplo de um semiperfeito e semiperfeito: se n e soma de
   divisores d_i, entao kn e soma dos k d_i, que dividem kn. Quando a
   varredura acha um semiperfeito, marca todos os seus multiplos, e esses
   nunca mais pedem a soma de subconjuntos.
"""

from array import array
from math import isqrt


def somas_de_divisores(n):
    """s[m] = soma dos divisores proprios de m, para m de 0 a n."""
    s = array('q', [0]) * (n + 1)
    for d in range(1, n // 2 + 1):
        for m in range(2 * d, n + 1, d):
            s[m] += d
    return s


def divisores(n):
    """Os divisores de n, em ordem crescente."""
    baixo = []
    alto = []
    for i in range(1, isqrt(n) + 1):
        if n % i == 0:
            baixo.append(i)
            if i * i != n:
                alto.append(n // i)
    return baixo + alto[::-1]


def alcanca(alvo, partes):
    """Algum subconjunto de `partes` soma exatamente `alvo`? Bitset num inteiro."""
    if alvo == 0:
        return True
    mascara = (1 << (alvo + 1)) - 1
    b = 1
    for d in partes:
        if d > alvo:
            break
        b = (b | (b << d)) & mascara
        if b >> alvo & 1:
            return True
    return False


class Varredura:
    """Classifica todo numero de 2 a n.

    Campos: estranhos (lista), perfeitos (lista), abundantes (quantos),
    testados (quantos pediram a soma de subconjuntos), herdados (abundantes
    que ja estavam marcados como multiplo de um semiperfeito), soma (o vetor
    s das somas de divisores proprios).
    """

    def __init__(self, n):
        self.n = n
        s = somas_de_divisores(n)
        self.soma = s
        semi = bytearray(n + 1)
        self.estranhos = []
        self.perfeitos = []
        self.abundantes = 0
        self.testados = 0
        self.herdados = 0
        for m in range(2, n + 1):
            sm = s[m]
            if sm < m:
                continue
            if sm == m:
                self.perfeitos.append(m)
            else:
                self.abundantes += 1
            if semi[m]:
                if sm > m:
                    self.herdados += 1
                continue
            if sm == m:
                ok = True
            else:
                self.testados += 1
                ok = alcanca(sm - m, divisores(m)[:-1])
            if ok:
                semi[m::m] = b'\x01' * len(range(m, n + 1, m))
            else:
                self.estranhos.append(m)

    def primitivos(self):
        """Os estranhos que nao sao multiplos de outro estranho."""
        r = []
        for w in self.estranhos:
            if not any(w % v == 0 for v in r):
                r.append(w)
        return r
