import csv

alturas = []

arquivo = open("hw_25000.csv", "r")

leitor = csv.reader(arquivo)

for linha in leitor:
    try:
        altura = float(linha[1])
        alturas.append(altura)
    except:
        continue

arquivo.close()

menor = min(alturas)
maior = max(alturas)
media = sum(alturas) / len(alturas)

print("Menor altura:", menor * 0.0254, "metros")
print("Maior altura:", maior * 0.0254, "metros")
print("Média das alturas:", media * 0.0254, "metros")

