from math import gcd, lcm
from time import sleep


def fervendo_vegetais():
    """
    O truque para ferver vegetais é garantir que todos os pedaços tenham
    aproximadamente o mesmo tamanho. Se não estiverem, os pequenos ficam
    muito moles ou os grandes ficam mal cozidos (ou ambos). Felizmente,
    você já ouviu falar da faca de cozinha, mas os avisos de seus pais
    sobre o uso de instrumentos afiados ainda ecoam em sua cabeça. Portanto,
    é melhor você usá-lo o mínimo possível. Você pode pegar um pedaço de um
    vegetal de peso W e cortá-lo arbitrariamente em dois pedaços de peso
    Wesquerdo e Wdireito, onde Wesquerdo + Wdireito = W. Esta operação
    constitui um “corte”. Dado um conjunto de pedaços de vegetais, determine
    o número mínimo de cortes necessários para fazer a proporção entre o menor
    e o maior pedaço resultante ficar acima de um determinado limite. A entrada
    começa com um número de ponto flutuante T com 2 dígitos decimais, 0,5 <T <1,
    e um inteiro positivo N ≤ 1 000. Em seguida, siga N pesos inteiros positivos
    W₁, W₂, ..., Wn. Todos os pesos são menores que 10⁶. A funçãp deve printar
    o número mínimo de cortes necessários para fazer a proporção entre a peça de
    peso mínimo resultante e a peça de peso máximo resultante estar acima de T.
    Você pode presumir que o número de cortes necessários seja inferior a 500.
    Para evitar problemas com números de ponto flutuante, você pode assumir que a
    resposta ótima para a proporção T é a mesma que para a proporção T + 0,0001.
    :return:
    """
    limite, n = input().split(" ")
    limite, n = float(limite), int(n)
    pedacos = list(map(int, input().split(" ")))
    pedacos.sort()
    cortes, cont = 0, 0
    mdc = gcd(*pedacos)
    mmc = lcm(pedacos[0], mdc)
    print(mmc)
    for i in range(len(pedacos)):
        razao = pedacos[0] / pedacos[i - 1]
        pedaco = pedacos[i - 1]
        print(pedaco, pedacos)
        while razao < limite:
            cortes += 1
            if gcd(pedacos[-1], pedacos[0]) == 1:
                pedacos.pop(-1)
                pedaco = pedacos[-1]
                cortes -= 1
            else:
                pedaco -= mmc
            pedacos.append(pedaco)
            pedacos.append(mmc)
            pedacos.sort()
            pedacos.pop()
            razao = pedacos[i] / pedacos[-1]
            print(len(set(pedacos)))
            temp = pedacos[-1]
            if len(set(pedacos)) == 2 and pedacos.count(pedacos[-1]) == 1:
                if pedacos[-1] - mmc == pedacos[0]:
                    pedacos[-1] -= mmc
                    cortes += 1
                    break
                while pedacos[0] / pedacos[-1] < limite:
                    pedacos[-1] -= 1
                    cont += 1
                pedacos.append(pedacos[-1])
                pedacos.append(temp - cont)
                break
            pedaco = max(pedacos)
            if mmc >= pedaco:
                mmc //= 2
            print(pedacos, mmc, razao)
            sleep(0.5)
            pedacos.sort()
    print(cortes)



if __name__ == '__main__':
    fervendo_vegetais()


"""
0.99 2
100 1000
0.99 3
2000 3000 4000
0.80 2
1000 1400
0.80 3
100 101 250
0.74 3
120 180 240
0.85 2
500 750
0.90 4
300 450 600 750
0.60 2
100 250
0.95 3
1000 1050 1100
0.80 3
150 200 350
0.70 2
80 115
0.99 2
500000 999999
0.55 4
10 19 35 50
0.88 4
400 400 400 900
"""

"""
9
3
6
6
2
3
10
1
28
7
1
1
5
1

"""