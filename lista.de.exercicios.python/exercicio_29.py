# O codigo vai pedir para o usuário digitar um número
numero = int(input("Digite um número: "))

# E vai verificar se o número é múltiplo de 3
if numero % 3 == 0:
    print(f"O número {numero} é múltiplo de 3")
else:
    print(f"O número {numero} não é múltiplo de 3")