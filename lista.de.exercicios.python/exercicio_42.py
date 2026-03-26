# O codigo vai fazer a soma
soma = 0

# E vai pedir 5 números ao usuário
for i in range(1, 6):
    numero = int(input(f"Digite o {i}º número: "))
    soma += numero  # adiciona o número à soma

# E vai exibir o resultado
print(f"A soma dos 5 números é {soma}")