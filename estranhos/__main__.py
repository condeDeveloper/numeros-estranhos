"""Linha de comando.

    python -m estranhos                 os estranhos ate 10^5
    python -m estranhos 1000000         ate um milhao (uns segundos)
    python -m estranhos 70              por que 70 e estranho e 72 nao
"""

import sys

from .juiz import divisores_proprios
from .medidas import varredura
from .nucleo import alcanca


def explica(n):
    d = divisores_proprios(n)
    s = sum(d)
    print('%d: divisores proprios %s, somam %d' % (n, ', '.join(map(str, d)), s))
    if s < n:
        print('   deficiente: nem todos juntos chegam em %d' % n)
    elif s == n:
        print('   perfeito: todos juntos dao exatamente %d' % n)
    elif alcanca(s - n, d):
        print('   abundante e semiperfeito: alguns somam %d (os que sobram somam a abundancia %d)' % (n, s - n))
    else:
        print('   ESTRANHO: abundante (sobra %d), e nenhum grupo de divisores soma %d' % (s - n, n))


def lista(n):
    v = varredura(n)
    print('ate %d: %d abundantes, %d estranhos, %d primitivos' % (n, v.abundantes, len(v.estranhos), len(v.primitivos())))
    print('   %d abundantes herdaram de um divisor semiperfeito, %d pediram a soma de subconjuntos' % (v.herdados, v.testados))
    print('   estranhos: %s%s' % (', '.join(map(str, v.estranhos[:30])), ' ...' if len(v.estranhos) > 30 else ''))
    print('   primitivos: %s' % ', '.join(map(str, v.primitivos())))


def main():
    args = sys.argv[1:]
    if args and args[0].isdigit() and int(args[0]) < 10000:
        explica(int(args[0]))
    else:
        lista(int(args[0]) if args else 10 ** 5)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
