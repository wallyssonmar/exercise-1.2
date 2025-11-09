numeroA = int(input("Escreva o primeiro número: "))
numeroB = int(input("Escreva o segundo número: "))
numeroC = int(input("Escreva o terceiro numero: "))

if (numeroA > numeroB and numeroB > numeroC):
    print(f"O terceiro número: {numeroC} é o menor.")
elif (numeroC > numeroA and numeroA > numeroB):
    print(f"O segundo número: {numeroB} é o menor.")
elif (numeroC > numeroB and numeroB > numeroA):
    print(f"O primeiro número: {numeroA} é o menor.")