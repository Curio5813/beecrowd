def bella_a_cachorrinha_sapeca():
    """
    Senhorita Nana ganhou uma cachorrinha bastante sapeca, chamada Bella. A cachorrinha
    estava fazendo muita bagunça e deixando sua dona de cabelos em pé. Para educá-la,
    Nana adotou uma abordagem de recompensa: sempre que Bella se comporta fazendo bagunça
    no máximo 3 vezes por semana, ela ganha seu biscoito favorito.

    Isso está dando certo, pois Bella é bastante inteligente e está percebendo que quando ela
    não faz tantas travessuras durante a semana, ela ganha seu biscoitinho. No entanto, Bella
    é muito arteira e algumas vezes acaba ultrapassando o limite máximo de bagunças estipulado
    por sua tutora, ficando então sem sua recompensa.

    Neste exercício, dado o número de bagunças que Bella fez durante a semana, você deverá informar
    se ela vai ganhar o biscoito ou não.

    Entrada
    Você irá receber um inteiro N (0 ≤ N ≤ 100), que representa a quantidade de vezes que Bella fez
    bagunça durante a semana.

    Saída
    Você deverá imprimir a resposta “vai ganhar o biscoito” (sem aspas), caso Bella atenda aos
    requisitos de dona Nana para ganhar o biscoito. Caso contrário, imprima “vai ficar sem o
    biscoito” (sem aspas).
    :return:
    """
    bagunca = int(input())
    if bagunca > 3:
        print("vai ficar sem o biscoito")
    elif 0 <= bagunca <= 3:
        print("vai ganhar o biscoito")


bella_a_cachorrinha_sapeca()
