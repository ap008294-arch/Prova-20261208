print("Programa para solicitar o deconto de uma loja")

valor_compra = float(input("Informe o valor da compra : R$ "))

print("escolha a forma de pagaemnto: ")
print("1 - Dinheiro ou Pix")
print("2 - Cartão a vista")
print("3 - Cartão parcelado") 

opcao = int(input("Digite a opção: "))
if opcao == 1:
    valor_final = valor_compra - (valor_compra * 0.10)
elif opcao == 2: 
    valor_final = valor_compra - (valor_compra * 0.05)
elif opcao == 3:
    parcelas = int(input("Informe a quantidade de parcela: "))
    if parcelas <= 3: 
        valor_final = valor_compra
    else:
        valor_final = valor_compra + (valor_compra * 0.15)

else: 
    print("Opção invalida!")
    valor_final = 0

print("Valor final da compra: R$", valor_final)
                   