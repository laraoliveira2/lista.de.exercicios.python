# O codigo vai pedir para o usuário digitar a altura em metros
altura = float(input("Digite sua altura em metros (ex: 1.75): "))

# E vai verificar se a altura é maior que 1.75
if altura > 1.75:
    print(f"Sua altura ({altura} m) é maior que 1.75 m")
else:
    print(f"Sua altura ({altura} m) não é maior que 1.75 m")