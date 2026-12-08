print("Programa para calcular uma função")
print 

def calcular(x):
    resultado = 3 * x * (x ** 2) - 3
    return resultado 
numero = float(input("Digite um numero: "))

resultado = calcular(numero)

print("Resultado:", resultado)