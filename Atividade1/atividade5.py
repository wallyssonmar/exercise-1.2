frase = input("Digite uma frase: ")
palavras = frase.split()
novaFrase = ""

for palavra in palavras:
    palavraInvertida = ""
    for letra in palavra:
        palavraInvertida = letra + palavraInvertida
    novaFrase = novaFrase + palavraInvertida + " "

print(novaFrase)