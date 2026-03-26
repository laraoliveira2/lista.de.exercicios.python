# O codigo vai solicitar ao usuário uma nota de 0 a 10
nota = float(input("Digite uma nota de 0 a 10: "))

# Vai mostrar se a nota está dentro do intervalo válido
if nota >= 0 and nota <= 10:
    
    # mostra a classificação da nota
    if nota < 5:
        print("Nota Baixa")
    elif nota < 7:
        #  entre 5 e 6.9 vai ser nota média
        print("Nota Média")
    else:
        # entre 7 e 10 vai ser nota alta
        print("Nota Alta")

else:
    # caso o numero não esteja  no codigo, a nota vai ser inválida
    print("Nota inválida")