numeroA = int(input("Digite um número: "))

numeroPrimo = True

for i in range(2,100):
    if i >= numeroA:
        break

    if numeroA % i == 0:
        numeroPrimo = False

if numeroPrimo:
    print(f"O numero {numeroA} é primo")
else:
    print(f"O numero {numeroA} não é primo")