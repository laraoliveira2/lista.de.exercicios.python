# O codigo vai solicitar ao usuário digitar a idade
idade = int(input("Digite sua idade: "))

# E vai verificar se a idade está na adolescência
if idade >= 13 and idade <= 17:
    print("Você é adolescente")
else:
    print("Você não é mais adolescente")