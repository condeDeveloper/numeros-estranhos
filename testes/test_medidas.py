"""Os numeros do README, presos. Todos sairam do medidor antes de entrar aqui."""

from estranhos.medidas import abundancias, custo, forma_2k_p_q, formas, por_faixa, restos_por_6, varredura

N = 10 ** 6


def test_por_faixa():
    assert por_faixa(N) == {
        100: (22, 1, 1), 1000: (246, 2, 2), 10000: (2488, 7, 7),
        100000: (24795, 204, 13), 1000000: (247545, 1765, 24)}


def test_nenhum_impar():
    assert all(w % 2 == 0 for w in varredura(N).estranhos)


def test_nenhum_multiplo_de_3():
    # par e multiplo de 3 e multiplo de 6, que e perfeito: herda o semiperfeito
    assert restos_por_6(N) == {2: 888, 4: 877}


def test_so_um_e_meio_por_cento_pede_a_soma():
    assert custo(N) == (247545, 243818, 3727)


def test_quinze_dos_24_primitivos_sao_2k_p_q():
    assert len(varredura(N).primitivos()) == 24
    assert forma_2k_p_q(N) == 15


def test_parte_impar_dos_primitivos_sem_quadrado():
    assert all(simples for (_, _, simples) in formas(N))


def test_abundancias():
    assert abundancias(N) == ((4, 70), (57268, 999670))
