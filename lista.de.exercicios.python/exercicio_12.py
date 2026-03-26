# O codigo vai solicitar para o usuário escolher um modo de transporte
transporte = input("Escolha um modo de transporte (carro, bicicleta, moto ou pé): ")

# Vai verifica qual transporte foi escolhido e mostrar a velocidade média
if transporte == "carro":
    print("Você escolheu carro. Velocidade média: 80 km/h")
elif transporte == "bicicleta":
    print("Você escolheu bicicleta. Velocidade média: 15 km/h")
elif transporte == "moto":
    print("Você escolheu moto. Velocidade média: 60 km/h")
elif transporte == "a pé":
    print("Você escolheu a pé. Velocidade média: 5 km/h")
    
    # caso o transporte escolhido não esteja no codigo, o comando vai mostrar que o transporte é inválido
else:
    print("Transporte inválido")