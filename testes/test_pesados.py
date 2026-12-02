"""Ate dez milhoes e o juiz ate 3 x 10^4, rodados uma vez no job das tabelas.

    pytest -m pesado
"""

import pytest

from estranhos import juiz
from estranhos.medidas import abundancias, custo, forma_2k_p_q, formas, por_faixa, restos_por_6, varredura

pytestmark = pytest.mark.pesado

N = 10 ** 7


def test_dez_milhoes():
    assert por_faixa(N)[N] == (2476737, 15554, 48)
    assert custo(N) == (2476737, 2449702, 27035)


def test_nenhum_impar_nem_multiplo_de_3():
    assert restos_por_6(N) == {2: 7782, 4: 7772}


def test_a_oeis_ate_dois_milhoes():
    v = varredura(N)
    assert juiz.impressao([w for w in v.estranhos if w <= 2 * 10 ** 6]) == juiz.IMPRESSAO_A006037_2E6
    assert [w for w in v.primitivos() if w <= 2 * 10 ** 6] == juiz.A002975


def test_formas_dos_48_primitivos():
    assert forma_2k_p_q(N) == 35
    assert all(simples for (_, _, simples) in formas(N))


def test_abundancia_maxima():
    assert abundancias(N)[1] == (711340, 9986410)


def test_juiz_ate_trinta_mil():
    j = juiz.estranhos_ate(30000)
    assert len(j) == 57
    assert j == [w for w in varredura(N).estranhos if w <= 30000]
