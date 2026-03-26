# O codigo vai solicitar um numero e precisar ser maior ou igual a 100.

while True:
    # Solicitaum número ao usuário
    num = float(input("Digite um número maior que 100: "))
    
    # E vai verificar se o número é maior que 100
    if num > 100:
        print("Número válido digitado!")
        break 
    else:
        print("Número está inválido. Tente novamente.")