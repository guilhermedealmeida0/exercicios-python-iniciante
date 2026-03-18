numero_secreto = 7
tentativas = 0

while True:
    chute = input("Tente adivinhar o número: ")
    chute = int(chute)
    tentativas += 1

    if chute == numero_secreto:
        print(f"🎉 Acertou em {tentativas} tentativas!")
        break
    else:
        print("❌ Errou, tenta de novo!")
