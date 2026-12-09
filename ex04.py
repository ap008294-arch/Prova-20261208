print("Progrma para identificar de qual região um DDD pertence")

ddd = { 51: "RS", 55:"RS",  11: "SP", 21: "RJ", 41: "PR", 47: "SC" }

numero = int(input("Informe o DDD: "))

if numero in ddd:
    print("O DDD pertence ao estado:", ddd[numero])
else: 
    print("DDD não encontrado!")







  