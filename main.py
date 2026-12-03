
def mostrar_tabuleiro(tabuleiro, vencedora=None):
    print("\n")

    # Símbolos que serão exibidos no tabuleiro
    valores = tabuleiro.copy()

    # Identifica a direção da vitória
    if vencedora:
        if vencedora == [0, 1, 2]:
            valores[0] = "X" if tabuleiro[0] == "X" else "O"
            print("       |       |")
            print(f"   {valores[0]}   |   {valores[1]}   |   {valores[2]}")
            print("=======|=======|=======")
            print(f"   {tabuleiro[3]}   |   {tabuleiro[4]}   |   {tabuleiro[5]}")
            print("_______|_______|_______")
            print(f"   {tabuleiro[6]}   |   {tabuleiro[7]}   |   {tabuleiro[8]}")
            return

    linhas = [
        [0, 1, 2],
        [3, 4, 5],
        [6, 7, 8]
    ]

    for numero, linha in enumerate(linhas):
        print(
            f"   {tabuleiro[linha[0]]}   |"
            f"   {tabuleiro[linha[1]]}   |"
            f"   {tabuleiro[linha[2]]}"
        )

        if numero < 2:
            print("_______|_______|_______")

    print("\n")


def verificar_vencedor(tabuleiro, jogador):
    combinacoes = [
        [0, 1, 2],
        [3, 4, 5],
        [6, 7, 8],
        [0, 3, 6],
        [1, 4, 7],
        [2, 5, 8],
        [0, 4, 8],
        [2, 4, 6]
    ]

    for combinacao in combinacoes:
        if all(tabuleiro[i] == jogador for i in combinacao):
            return combinacao

    return None


def jogar():
    print("=" * 35)
    print("         JOGO DA VELHA")
    print("=" * 35)

    tabuleiro = [str(i) for i in range(1, 10)]
    jogador = "X"
    jogadas = 0

    while True:
        mostrar_tabuleiro(tabuleiro)

        print(f"Vez do jogador: {jogador}")

        try:
            posicao = int(input("Escolha uma posição (1-9): "))

        except ValueError:
            print("Digite um número válido!")
            continue

        if posicao < 1 or posicao > 9:
            print("Posição inválida! Escolha de 1 a 9.")
            continue

        indice = posicao - 1

        if tabuleiro[indice] in ["X", "O"]:
            print("Essa posição já está ocupada!")
            continue

        tabuleiro[indice] = jogador
        jogadas += 1

        vencedora = verificar_vencedor(tabuleiro, jogador)

        if vencedora:
            mostrar_tabuleiro(tabuleiro, vencedora)

            print("=" * 35)
            print(f"   PARABÉNS! JOGADOR {jogador} VENCEU!")
            print("=" * 35)

            break

        if jogadas == 9:
            mostrar_tabuleiro(tabuleiro)

            print("=" * 35)
            print("       EMPATE! NINGUÉM VENCEU.")
            print("=" * 35)

            break

        jogador = "O" if jogador == "X" else "X"

    novamente = input(
        "\nDeseja jogar novamente? (s/n): "
    ).strip().lower()

    if novamente == "s":
        jogar()
    else:
        print("\nObrigado por jogar!")
        print("Até a próxima!")


if __name__ == "__main__":
    jogar()
