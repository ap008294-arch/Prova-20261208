print("Programa para solicitar 12 valores")

lista = []

for i in range(12):
    numero = float(input(f"Digite o {i + 1}° numero: "))
    lista.append(numero)

lista.sort()

print("lista em ordem crescente:" , lista)

print("Os 10 valores do meio são:")

meio = lista[1:11]
    
print("meio")
print("Quntidade de valores:", len(meio))


