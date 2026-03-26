# O codigo vai pedir para o usuário digitar um número
numero = float(input("Digite um número: "))

# E vai verificar se o número é positivo, negativo ou zero
if numero > 0:
    print(f"O número {numero} é positivo")
elif numero < 0:
    print(f"O número {numero} é negativo")
else:
    # se não é maior nem menor, então é zero
    print("O número é zero")