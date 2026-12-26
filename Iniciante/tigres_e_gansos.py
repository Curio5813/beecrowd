def tigre_e_gansos():
    """
    Cris acabou de montar um zoológico. Por estar no início, o zoológico tem
    por enquanto apenas Tigres e Gansos.

    Cris decidiu contratar um gerente para auxiliar na administração do seu novo
    negócio. Por isso, criou um processo seletivo com a seguinte questão:

    O meu zoológico tem apenas Tigres e Gansos. Seja A a quantidade total de animais
    e P a quantidade total de patas, informe quantos Tigres e quantos Gansos existem
    no zoológico.

    Como você pretende ganhar essa vaga de gerente, você deve resolver corretamente
    a questão proposta por Cris. Lembre-se que os Tigres possuem 4 patas e os Gansos
    possuem 2 patas.


    Entrada

    A entrada contém duas linhas. A primeira linha representa o inteiro A (1 ≤ A ≤ 230),
    que indica a quantidadetotal de animais. A segunda linha representa o inteiro P
    (1 ≤ P ≤ 230), que indica a quantidade total de patas.


    Saída

    A saída deve conter 2 inteiros, um em cada linha. A primeira linha representa a
    quantidade de Tigres e a segunda linha representa a quantidade de Gansos existentes
    no zoológico. É garantido que todos os casos de teste foram feitos de forma que
    nenhuma resposta será um valor decimal, não se preocupe com isso.

    Explicação do primeiro caso de teste: A quantidade total de animais no zoológico é
    150 e a quantidade total de patas é 500. Com isso temos que A = 150 e P = 500. Como
    resposta, temos 100 Tigres e 50 Gansos (observe que essas quantidades somadas são
    iguais ao número de animais no zoológico). A quantidade de patas dos tigres é igual
    a 400 e a quantidade de patas dos gansos é igual a 100 (observe que essas quantidades
    somadas são iguais ao número total de patas no zoológico).
    :return:
    """
    animais = int(input())
    patas = int(input())
    tigres = (patas - animais * 2) // 2
    gansos = animais- tigres
    print(tigres)
    print(gansos)


tigre_e_gansos()
