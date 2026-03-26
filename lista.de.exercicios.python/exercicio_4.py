# Vai solicitar para o usuário digitar uma cor
cor = input("Digite uma cor (vermelho, branco, azul): ")

# O codigo vai verifica qual cor foi digitada
if cor == "vermelho":
    print("Você escolheu vermelho!")
elif cor == "branco":
    print("Você escolheu branco!")
elif cor == "azul":
    print("Você escolheu azul!")
else:
    # Se a cor digitada não estiver nas opções o comando vai mostrar que a cor é inválida
    print("Cor inválida")