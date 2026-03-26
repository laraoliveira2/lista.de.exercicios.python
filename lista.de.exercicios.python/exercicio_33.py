# O codigo vai pedir para o usuário digitar o valor do produto
valor = float(input("Digite o valor do produto: R$ "))

# E vai calcular o desconto de 10%
desconto = valor * 0.10

# E vai calcular o valor final com desconto
valor_final = valor - desconto

# Vai mostrar os resultados
print(f"Valor original: R$ {valor}")
print(f"Desconto (10%): R$ {desconto}")
print(f"Valor final: R$ {valor_final}")