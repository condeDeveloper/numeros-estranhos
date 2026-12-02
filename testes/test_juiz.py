"""A definicao crua contra a varredura com complemento e heranca, e a OEIS."""

from estranhos import juiz
from estranhos.medidas import varredura
from estranhos.nucleo import Varredura


def test_semiperfeito_de_cabeca():
    assert juiz.semiperfeito(12)  # 2 + 4 + 6
    assert juiz.semiperfeito(20)  # 1 + 4 + 5 + 10
    assert not juiz.semiperfeito(70)
    assert juiz.estranho(70) and not juiz.estranho(72)


def test_juiz_ate_dez_mil():
    assert juiz.estranhos_ate(10000) == Varredura(10000).estranhos


def test_a_oeis_ate_um_milhao():
    assert juiz.impressao(varredura(10 ** 6).estranhos) == juiz.IMPRESSAO_A006037_1E6


def test_primitivos_da_oeis_ate_um_milhao():
    assert varredura(10 ** 6).primitivos() == [x for x in juiz.A002975 if x <= 10 ** 6]
