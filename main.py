import random

def carregar_palavras():
    with open("palavras.txt", "r", encoding="utf-8") as arquivo:
        palavras = arquivo.read().splitlines()
    return palavras

def escolher_palavra(palavras):
    return random.choice(palavras)

def jogar():
    palavras = carregar_palavras()
    palavra = escolher_palavra(palavras).lower()
    
    letras_descobertas = ["_"] * len(palavra)
    tentativas = 6
    letras_erradas = []

    print("🎮 Bem-vindo ao Jogo da Forca!")

    while tentativas > 0 and "_" in letras_descobertas:
        print("\nPalavra:", " ".join(letras_descobertas))
        print("Erros:", letras_erradas)
        print("Tentativas restantes:", tentativas)

        letra = input("Digite uma letra: ").lower()

        if letra in letras_descobertas or letra in letras_erradas:
            print("Você já tentou essa letra!")
            continue

        if letra in palavra:
            for i in range(len(palavra)):
                if palavra[i] == letra:
                    letras_descobertas[i] = letra
        else:
            letras_erradas.append(letra)
            tentativas -= 1

    if "_" not in letras_descobertas:
        print("\n🎉 Você venceu! A palavra era:", palavra)
    else:
        print("\n💀 Você perdeu! A palavra era:", palavra)

if __name__ == "__main__":
    jogar()