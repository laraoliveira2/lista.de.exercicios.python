# O codigo vai pedir para o usuário digitar uma palavra
palavra = input("Digite uma palavra: ")

# E vai verificar se a palavra tem mais de 5 letras
if len(palavra) > 5:
    print(f"A palavra '{palavra}' tem mais de 5 letras")
else:
    print(f"A palavra '{palavra}' tem 5 letras ou menos")