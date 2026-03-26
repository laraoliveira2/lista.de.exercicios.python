# O codigo vai solicitar ao usuário um número
numero = int(input("Digite um número: "))

# vai verifica se o número é par
if numero % 2 == 0:
    # % 2 == 0 significa que o número é par
    print("O número é par")
else:
    # se não for par, é ímpar
    print("O número é ímpar")