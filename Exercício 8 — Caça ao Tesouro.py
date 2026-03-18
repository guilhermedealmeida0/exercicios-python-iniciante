tabuleiro = [
    [" ", " ", " "],
    [" ", " ", " "],
    [" ", " ", " "]
]

linha_tesouro = 1
coluna_tesouro = 2
tentativas = 0
max_tentativas = 5

while tentativas < max_tentativas:

    for linha_tabuleiro in tabuleiro:
        print(linha_tabuleiro)

    linha = int(input("Escolha a linha (0 a 2): "))
    coluna = int(input("Escolha a coluna (0 a 2): "))

    if linha < 0 or linha > 2 or coluna < 0 or coluna > 2:
        print("❌ Posição inválida!")
        continue

    if tabuleiro[linha][coluna] == "X":
        print("⚠️ Você já tentou essa posição!")
        continue

    if linha == linha_tesouro and coluna == coluna_tesouro:
        tabuleiro[linha][coluna] = "💎"
        print("🎉 Você encontrou o tesouro!")
        break
    else:
        tabuleiro[linha][coluna] = "X"
        print("❌ Nada aqui...")

    tentativas += 1