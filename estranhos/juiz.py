"""O juiz: a definicao crua, sem complemento e sem heranca.

Para cada numero, lista os divisores por divisao, soma, e se for abundante
procura um subconjunto que some EXATAMENTE n (nao a abundancia), com um
conjunto de somas alcancaveis (set do Python, nao bitset). Nao marca multiplo
nenhum: cada numero e decidido sozinho.

As impressoes digitais (termos, soma, hash) sao dos b-files da OEIS,
calculadas por programa direto do arquivo baixado.
"""

MODULO = (1 << 61) - 1

# A006037 (estranhos) ate 10^6: 1765 termos, de 70 a 999670
IMPRESSAO_A006037_1E6 = (1765, 855729094, 2237829720456702249)

# A006037 ate 2 x 10^6: 3365 termos, de 70 a 1999970
IMPRESSAO_A006037_2E6 = (3365, 3244743872, 643610047824927721)

# A002975 (estranhos primitivos) ate 2 x 10^6
A002975 = [70, 836, 4030, 5830, 7192, 7912, 9272, 10792, 17272, 45356, 73616, 83312, 91388, 113072, 243892, 254012, 338572, 343876, 388076, 519712, 539744, 555616, 682592, 786208, 1188256, 1229152, 1713592, 1901728]


def impressao(valores):
    h = s = n = 0
    for x in valores:
        h = (h * 1000003 + x) % MODULO
        s = (s + x) % MODULO
        n += 1
    return n, s, h


def divisores_proprios(n):
    return [d for d in range(1, n) if n % d == 0]


def semiperfeito(n):
    """Algum subconjunto dos divisores proprios soma n?"""
    alcancadas = {0}
    for d in divisores_proprios(n):
        alcancadas |= {x + d for x in alcancadas if x + d <= n}
        if n in alcancadas:
            return True
    return False


def estranho(n):
    return sum(divisores_proprios(n)) > n and not semiperfeito(n)


def estranhos_ate(n):
    return [m for m in range(2, n + 1) if estranho(m)]
