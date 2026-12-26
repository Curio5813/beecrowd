def copos_empilhados():
    """
    Descrição do problema


    Enila era uma excelente aluna e competidora nas maratonas de programação.
    Atualmente ela está como professora de lógica, e propôs um desafio para os
    seus alunos: quebrar o recorde local da maior pilha de copos plásticos de
    café. A pilha deveria ser formada com o primeiro copo com a boca voltada para
    cima, o seguinte com a boca voltada para baixo, o seguinte com a boca voltada
    para cima, e assim sucessivamente. Depois de um minuto, os copos da pilha eram
    contados, e se tivessem mais copos que no recorde atual, tal recorde seria quebrado.
    Agora Enila conta com a tua ajuda para desenvolver um código que faça a verificação
    do recorde.



    Entrada


    A entrada consiste em vários casos de teste. Cada caso contém dois números A (1 ≤
    A ≤ 100) e B (1 ≤ B ≤ 100), representando a quantidade de copos da pilha do recorde
    atual e a quantidade de copos da pilha feita na aula, respectivamente.



    Saída


    Para cada caso de teste, imprima “ok” caso o recorde tenha sido superado ou “no”,
    caso não tenha sido superado.
    :return:
    """
    entrada = list(map(int, input().split()))
    antes, atual = entrada[0], entrada[1]
    if antes >= atual:
        print('no')
    else:
        print('ok')


copos_empilhados()
