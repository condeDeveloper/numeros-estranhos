"""Medidor: as tabelas do README em markdown.

    python ferramentas/medidor.py          ate 10^6 (uns segundos)
    python ferramentas/medidor.py --tudo   ate 10^7, e o juiz ate 3 x 10^4
"""

import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from estranhos import juiz  # noqa: E402
from estranhos.medidas import abundancias, custo, formas, por_faixa, restos_por_6, varredura  # noqa: E402


def main():
    tudo = '--tudo' in sys.argv
    t0 = time.time()
    n = 10 ** 7 if tudo else 10 ** 6

    t = time.time()
    v = varredura(n)
    print('## Varredura ate %d (%.1f s)' % (n, time.time() - t))
    print()
    print('| ate | abundantes | estranhos | primitivos | estranhos impares |')
    print('|---|---|---|---|---|')
    for x, (ab, est, pr) in por_faixa(n).items():
        impares = sum(1 for w in v.estranhos if w <= x and w % 2)
        print('| %d | %d | %d | %d | %d |' % (x, ab, est, pr, impares))

    print()
    ab, her, tes = custo(n)
    print('## Quem precisou da soma de subconjuntos')
    print()
    print('| abundantes | herdaram de um divisor semiperfeito | pediram a soma | fracao que pediu |')
    print('|---|---|---|---|')
    print('| %d | %d | %d | %.2f%% |' % (ab, her, tes, 100 * tes / ab))

    print()
    print('## Restos por 6')
    print()
    print('| resto | estranhos |')
    print('|---|---|')
    for r, q in restos_por_6(n).items():
        print('| %d | %d |' % (r, q))

    print()
    print('## Os primitivos e suas formas')
    print()
    print(', '.join(map(str, v.primitivos())))
    print()
    print('| expoente do 2 | primos impares distintos | todos com expoente 1 | primitivos |')
    print('|---|---|---|---|')
    for (k, i, s), q in sorted(formas(n).items()):
        print('| %d | %d | %s | %d |' % (k, i, 'sim' if s else 'nao', q))

    print()
    (amin, wmin), (amax, wmax) = abundancias(n)
    print('## Abundancia dos estranhos: a menor e %d (%d), a maior e %d (%d)' % (amin, wmin, amax, wmax))

    print()
    print('## A OEIS')
    print()
    print('| lista | da varredura | iguais |')
    print('|---|---|---|')
    a1 = [w for w in v.estranhos if w <= 10 ** 6]
    print('| A006037 ate 10^6 | %d | %s |' % (len(a1), 'sim' if juiz.impressao(a1) == juiz.IMPRESSAO_A006037_1E6 else 'NAO'))
    if n >= 2 * 10 ** 6:
        a2 = [w for w in v.estranhos if w <= 2 * 10 ** 6]
        print('| A006037 ate 2 x 10^6 | %d | %s |' % (len(a2), 'sim' if juiz.impressao(a2) == juiz.IMPRESSAO_A006037_2E6 else 'NAO'))
        p2 = [w for w in v.primitivos() if w <= 2 * 10 ** 6]
        print('| A002975 ate 2 x 10^6 | %d | %s |' % (len(p2), 'sim' if p2 == juiz.A002975 else 'NAO'))

    print()
    m = 30000 if tudo else 5000
    t = time.time()
    j = juiz.estranhos_ate(m)
    print('## O juiz sem complemento e sem heranca, ate %d: %d estranhos, %s (%.1f s)' % (
        m, len(j), 'iguais aos da varredura' if j == [w for w in v.estranhos if w <= m] else 'DIFERENTES', time.time() - t))

    print()
    print('medido em %.1f s' % (time.time() - t0))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
