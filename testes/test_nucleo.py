"""Somas de divisores, soma de subconjuntos e a varredura, em casos de cabeca."""

from estranhos.nucleo import Varredura, alcanca, divisores, somas_de_divisores


def test_somas_de_divisores():
    s = somas_de_divisores(30)
    assert s[6] == 6 and s[12] == 16 and s[28] == 28 and s[13] == 1 and s[1] == 0


def test_divisores():
    assert divisores(70) == [1, 2, 5, 7, 10, 14, 35, 70]
    assert divisores(36) == [1, 2, 3, 4, 6, 9, 12, 18, 36]


def test_alcanca():
    assert alcanca(4, [1, 3, 5])
    assert not alcanca(4, [1, 2, 5, 7])  # a abundancia do 70 e 4, e 1 + 2 = 3
    assert alcanca(0, [])


def test_70_e_o_primeiro():
    v = Varredura(1000)
    assert v.estranhos == [70, 836]


def test_perfeitos_ate_dez_mil():
    assert Varredura(10000).perfeitos == [6, 28, 496, 8128]


def test_abundantes_ate_100():
    v = Varredura(100)
    assert v.abundantes == 22  # 12, 18, 20, 24, 30, 36, 40, 42, 48, 54, 56, 60, 66, 70, 72, 78, 80, 84, 88, 90, 96, 100


def test_herdados_mais_testados_e_tudo():
    v = Varredura(50000)
    assert v.herdados + v.testados == v.abundantes


def test_multiplo_de_estranho_pode_ser_estranho():
    v = Varredura(20000)
    assert 70 * 149 in v.estranhos  # 10430
    assert 10430 not in v.primitivos()


def test_primitivos():
    assert Varredura(20000).primitivos() == [70, 836, 4030, 5830, 7192, 7912, 9272, 10792, 17272]
