perguntas = [
    ["Qual linguagem estamos aprendendo?", "python"],
    ["Quanto é 2+2?", "4"],
    ["Qual cor do céu?", "azul"]
]

acertos = 0

for pergunta in perguntas:
    resposta_usuario = input(pergunta[0]).lower()

    if resposta_usuario == pergunta[1]:
        print("✅ Acertou!")
        acertos += 1
    else:
        print("❌ Errou!")
print(f"🎯 Você acertou {acertos} perguntas!")