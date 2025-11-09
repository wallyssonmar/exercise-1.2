ladoA = int(input("Escreva o lado A do triangulo: "))
ladoB = int(input("Escreva o lado B do triangulo: "))
ladoC = int(input("Escreva o lado C do triangulo: "))

if (ladoA + ladoB > ladoC and ladoA + ladoC > ladoB and ladoB + ladoC > ladoA):
    print("Formou um triangulo")
else:
    print("Não formou um triangulo")