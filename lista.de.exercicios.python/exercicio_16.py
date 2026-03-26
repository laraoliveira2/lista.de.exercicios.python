# O codigo vai solicitar ao usuário digitar o tipo de combustível
combustivel = input("Digite o tipo de combustível (gasolina, etanol, diesel, alcool): ")

# E vai verificar qual combustível foi escolhido e mostrar o preço por litro
if combustivel == "gasolina":
    print("Você escolheu gasolina. Preço: R$ 7,50 por litro")
elif combustivel == "etanol":
    print("Você escolheu etanol. Preço: R$ 6,00 por litro")
elif combustivel == "diesel":
    print("Você escolheu diesel. Preço: R$ 5,80 por litro")
elif combustivel == "alcool":
    print("Você escolheu álcool. Preço: R$ 4,50 por litro")
    
    # Se o combustível escolhido não estiver no código, o comando vai mostrar que o combustível é inválido
else:
    print("Combustível inválido")