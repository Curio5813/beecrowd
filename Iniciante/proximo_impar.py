def proximo_impar():
    """
    Ygor é professor de programação e ensinou aos seus alunos como identificar
    se um número é par ou ímpar.

    Agora ele está preparando uma prova com esse conteúdo e criou a seguinte questão:

    Dado um número inteiro N, qual é o primeiro número ímpar maior que N?

    Como você é um dos alunos do professor Ygor, também precisa resolver esse problema.


    Entrada

    A entrada contém um único número inteiro N ( 1 ≤ N ≤ 10^5 ).


    Saída

    A saída deve conter um número inteiro que representa o primeiro número ímpar maior que N .
    :return:
    """
    n = int(input())
    if n % 2 == 0:
        print(n + 1)
    else:
        print(n + 2)


proximo_impar()
