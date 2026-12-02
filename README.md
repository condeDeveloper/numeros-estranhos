# numeros-estranhos

Números estranhos em Python 3.10+, sem dependência nenhuma: todos até dez milhões, por uma
varredura que quase nunca precisa da soma de subconjuntos, e um juiz que decide cada número
sozinho, pela definição crua.

## O que é

Um número é **abundante** quando a soma dos divisores próprios passa dele: em 12,
`1 + 2 + 3 + 4 + 6 = 16`. É **semiperfeito** quando alguns desses divisores somam exatamente
ele: `12 = 2 + 4 + 6`. Quase todo abundante é semiperfeito. Os que não são se chamam
**estranhos** (Benkoski, 1972).

O menor é 70. Os divisores próprios são 1, 2, 5, 7, 10, 14 e 35, e somam 74. Para tirar 70
de 74 seria preciso deixar de fora divisores que somem 4, e nenhum grupo deles soma 4.

## Os quatro achados

- **Até dez milhões há 15.554 estranhos, e nenhum é ímpar.** Até 2 x 10^6, a lista bate
  termo a termo com A006037 (3.365 números). Ninguém sabe se existe estranho ímpar, e
  nesta faixa não aparece um.
- **Nenhum é múltiplo de 3, e a razão é o 6.** Todo múltiplo de um semiperfeito é
  semiperfeito: se `n` é soma de alguns divisores, `kn` é soma dos mesmos vezes `k`. O 6 é
  perfeito (`1 + 2 + 3`), então todo múltiplo de 6 é semiperfeito. Como os estranhos daqui
  são todos pares, ser múltiplo de 3 os faria múltiplos de 6. Os 15.554 deixam resto 2
  (7.782) ou 4 (7.772) na divisão por 6.
- **Só 1,09% dos abundantes pede a soma de subconjuntos.** Dos 2.476.737 abundantes até
  10^7, 2.449.702 já tinham um divisor semiperfeito e herdaram a resposta sem conta. Os
  27.035 restantes passam pela soma de subconjuntos, e mesmo ela é barata: o alvo não é
  `n`, é a abundância, quase sempre muito menor.
- **Os primitivos são quase todos `2^k p q`.** Um estranho é primitivo quando não é
  múltiplo de outro estranho (10.430 = 70 x 149 não é primitivo). Até 10^7 são 48, e 35
  deles têm a forma `2^k p q`, com `p` e `q` primos ímpares distintos. Nos 48, a parte
  ímpar nunca tem fator repetido. Até 2 x 10^6, a lista é a de A002975.

## Até 10^7

| até | abundantes | estranhos | primitivos | estranhos ímpares |
|---|---|---|---|---|
| 100 | 22 | 1 | 1 | 0 |
| 1.000 | 246 | 2 | 2 | 0 |
| 10.000 | 2.488 | 7 | 7 | 0 |
| 100.000 | 24.795 | 204 | 13 | 0 |
| 1.000.000 | 247.545 | 1.765 | 24 | 0 |
| 10.000.000 | 2.476.737 | 15.554 | 48 | 0 |

A varredura até 10^7 leva pouco mais de um minuto. A menor abundância entre os estranhos é a
do 70 (sobra 4), e a maior é a do 9.986.410 (sobra 711.340).

## As formas dos 48 primitivos

| expoente do 2 | primos ímpares distintos | primitivos |
|---|---|---|
| 1 | 2 | 1 |
| 1 | 3 | 2 |
| 1 | 4 | 1 |
| 2 | 2 | 1 |
| 2 | 3 | 7 |
| 3 | 2 | 5 |
| 3 | 3 | 3 |
| 4 | 2 | 3 |
| 5 | 2 | 10 |
| 6 | 2 | 15 |

Todos os primos ímpares aparecem com expoente 1.

## Como a varredura evita a soma de subconjuntos

**O complemento.** Se os divisores próprios somam `s > n`, escolher alguns que somem `n` é o
mesmo que escolher os outros, que somam `s - n`. A soma de subconjuntos passa a ter como alvo
a abundância, e o conjunto das somas alcançáveis cabe num inteiro de `s - n + 1` bits.

**A herança.** Quando a varredura acha um semiperfeito, marca todos os seus múltiplos, que
nunca mais pedem conta. Os perfeitos (6, 28, 496, 8128) entram aqui também.

## O juiz

`juiz.py` não usa nenhum dos dois atalhos. Para cada número, lista os divisores por divisão,
e se o número for abundante procura um subconjunto que some exatamente `n`, com um `set` de
somas alcançáveis. Não marca múltiplo nenhum. Até 30.000 ele acha os mesmos 57 estranhos que
a varredura, em uns três minutos. Acima disso, quem confere são as impressões digitais (quantidade, soma e hash)
dos b-files da OEIS.

## O que as medidas me corrigiram

- **O primeiro protótipo levou três minutos para chegar a um milhão.** A soma de
  subconjuntos já era pelo complemento, mas a lista de divisores de cada candidato era
  montada testando todo `d` até `n/2`. Com os divisores tirados até a raiz, o mesmo milhão
  sai em pouco mais de um segundo, com os mesmos 1.765 estranhos.

- **Escrevi neste README quantos estranhos o juiz acha até 30.000 antes de ler o
  medidor.** O rascunho dizia 22, e são 57. O número agora está preso no teste pesado, que
  roda o juiz até 30.000.

A varredura bateu com A006037 e A002975 na primeira rodada.

## Rodar

```bash
pip install -e ".[dev]"
pytest                          # a bateria rápida
pytest -m pesado                # até 10^7 e o juiz até 30.000
python -m estranhos             # até 10^5
python -m estranhos 70          # por que 70 é estranho
python ferramentas/medidor.py --tudo
```

## Mapa

| arquivo | o que faz |
|---|---|
| `estranhos/nucleo.py` | somas de divisores, soma de subconjuntos em bitset, a varredura com herança |
| `estranhos/juiz.py` | a definição crua, número por número, e as impressões da OEIS |
| `estranhos/medidas.py` | contagens, restos por 6, primitivos e formas, abundâncias |
| `ferramentas/medidor.py` | imprime as tabelas deste README |
| `testes/test_medidas.py` | os números acima, presos |
| `testes/test_pesados.py` | até 10^7 |

26 testes. MIT.
