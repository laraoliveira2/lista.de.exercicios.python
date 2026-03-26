# O codigo vai pedir algumas palavras e vai parar só quando o usuário digitar "sair"


while True:
    # solicita uma palavra ao usuário
    palavra = input("Digite uma palavra (ou 'sair' para encerrar): ")
    
    # E Verifica se o usuário digitou "sair"
    if palavra.lower() == "sair":
        print("Programa encerrado.")
        break  
    
