def itens_do_bau():
    """
    Geraldo é um bruxo com habilidades mágicas aprimoradas e costuma ajudar
    camponeses em tarefas que envolvem criaturas místicas. Durante suas aventuras,
    ele encontra baús contendo objetos mágicos.

    Nesta região específica, os baús podem conter apenas quatro tipos de itens: arco,
    escudo, espada e pocao.

    Geraldo está cansado demais para contabilizar o que encontrou em seu dia de trabalho
    e decidiu contratar seus serviços. Dado o registro de itens encontrados, determine
    a quantidade exata de cada um dos quatro tipos de itens.


    Entrada

    A primeira linha contém um inteiro N (1 ≤ N ≤ 100), indicando a quantidade total de
    itens encontrados por Geraldo durante o dia.

    As próximas N linhas contêm uma palavra representando o nome de um item encontrado,
    podendo ser apenas arco, escudo, espada ou pocao.


    Saída

    Imprima quatro linhas, cada uma contendo o nome do item e a quantidade de vezes que
    ele foi encontrado, separados por um espaço. A saída deve ser apresentada exatamente
    na seguinte ordem: arco, escudo, espada e pocao.
    :return:
    """
    arco, escudo, espada, pocao = 0, 0, 0, 0
    n = int(input())
    for i in range(n):
        item = input()
        if item == 'arco':
            arco += 1
        if item == 'escudo':
            escudo += 1
        if item == 'espada':
            espada += 1
        if item == 'pocao':
            pocao += 1
    print(f"arco {arco}")
    print(f"escudo {escudo}")
    print(f"espada {espada}")
    print(f"pocao {pocao}")


itens_do_bau()
