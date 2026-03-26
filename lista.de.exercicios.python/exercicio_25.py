# O codigo vai pedir para o usuário digitar um número de 0 a 20
numero = int(input("Digite um número de 0 a 20: "))

# E vai verificar se o número está entre 10 e 15
if numero >= 10 and numero <= 15:
    print(f"O número {numero} está entre 10 e 15")
else:
    print(f"O número {numero} não está entre 10 e 15")