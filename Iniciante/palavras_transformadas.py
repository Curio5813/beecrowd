from collections import deque


def palavras_transformadas():
    """
    A equipe Amigos do Gaguinho, do IFSULDEMINAS - Campus Muzambinho, está criando um grupo no ZapWatts para ensinar muitos truques de programação. Mas você se engana ao pensar que entrar no grupo é algo simples. Para conseguir uma vaga é necessário resolver um desafio, sendo ele o seguinte: Você recebe duas palavras de mesmo tamanho, S e T. O seu objetivo é transformar T em S, com o menor custo possível, podendo alterar as letras da palavra T. O custo para alterar uma letra de T é basicamente a menor distância da letra a ser trocada até letra que será colocada no lugar. Considere que o alfabeto é circular, ou seja, a letra ‘a’ é vizinha da letra ‘z’ e a menor distância de ‘a’ para ‘z’ (ou vice-versa) é de 1. Veja a imagem a seguir para melhor compreensão.

    [imagem](https://judge.beecrowd.com/img/7.0/internal-min.svg)

    Exemplo:

    Seja S = “azur”, T = “aala”. Veja a seguir os custos para trocar as letras de T
    (caso necessário) para que T se transforme em S.

        S[0] e T[0], ambas as letras são iguais, portanto não há necessidade de alterar a
        letra T[0]. Com isso, Custo 0.
        S[1] e T[1], nesse caso, temos diferenças de letras. A letra ‘a’ encontrada em
        T[1] precisa ser substituída por ‘z’, que é a letra encontrada em S[1]. Com isso,
        Custo 1 (menor distância de ‘a’ para ‘z’ em nosso alfabeto circular).
        S[2] e T[2], nesse caso, também temos diferenças de letras. A letra ‘l’ encontrada
        em T[2] precisa ser substituída por ‘u’, que é a letra encontrada em S[2].
        Com isso, Custo 9 (menor distância de ‘l’ para ‘u’ em nosso alfabeto circular).
        S[3] e T[3], mais uma diferença de letras. A letra ‘a’ encontrada em T[3] precisa
        ser substituída por ‘r’, que é a letra encontrada em S[3]. Com isso, Custo 9
        (menor distância de ‘a’ para ‘r’ em nosso alfabeto circular).

    Com isso, o menor custo para transformar T em S é de 0 + 1 + 9 + 9 = 19.

    Sua tarefa neste exercício é: dadas duas palavras S e T, informar qual é o menor custo
    para transformar T em S, seguindo os passos mostrados na descrição acima.

    Entrada

    A primeira linha de entrada contém a palavra S (3 ≤ |S| ≤ 104 ) e a segunda linha
    contém a palavra T (|T| é sempre igual a |S|). É garantido que as duas palavras
    terão somente letras minúsculas e nenhum espaço ou caractere especial.

    Atenção: A anotação |S| significa o tamanho da palavra S (o mesmo vale para T).

    Saída

    A saída deve conter um inteiro, representando o menor custo para transformar T
    em S.
    :return:
    """
    alfabeto, idx, posicao1, posicao2, custo = [], 0, 0, 0, 0
    for i in 'abcdefghijklmnopqrstuvwxyz':
        alfabeto.append(i)
    s = input().strip()
    t = input().strip()
    for i in range(len(s)):
        idx = alfabeto.index(t[i])
        fila = deque(alfabeto)
        cont1, cont2 = 0, 0
        while fila[idx] != s[i]:
            fila.rotate(1)
            cont1 += 1
        else:
            posicao1 = cont1
        fila = deque(alfabeto)
        while fila[idx] != s[i]:
            fila.rotate(-1)
            cont2 += 1
        else:
            posicao2 = cont2
        if posicao1 <= posicao2:
            custo += posicao1
        elif posicao2 < posicao1:
            custo += posicao2
    print(custo)


palavras_transformadas()
