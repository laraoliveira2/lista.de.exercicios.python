# O codigo vai pedir para o usuário digitar um número
numero = float(input("Digite um número: "))

# E vai verificar se o número é maior, menor ou igual a 10
if numero > 10:
    print("O número é maior que 10")
elif numero < 10:
    print("O número é menor que 10")
else:
    # se o numero não for maior nem menor, então vai ser igual a 10
    print("O número é igual a 10")