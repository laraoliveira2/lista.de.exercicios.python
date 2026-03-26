# O codigo vai pedir para o usuário digitar a idade
idade = int(input("Digite sua idade: "))

# E vai verificar se a pessoa pode votar (idade >= 16)
if idade >= 16:
    print(f"Você tem {idade} anos e já pode votar ")
else:
    print(f"Você tem {idade} anos e ainda não pode votar ")