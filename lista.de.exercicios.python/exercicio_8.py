# O codigo vai solicitar ao usuário o estado civil
estado = input("Digite seu estado civil (solteiro, casado, divorciado, viúvo): ")


# vai mostrar qual estado civil foi solicitado
if estado == "solteiro":
    print("Você está solteiro!")
elif estado == "casado":
    print("Você está casado!")
elif estado == "divorciado":
    print("Você está divorciado!")
elif estado == "viúvo":
    print("Você está viúvo!")
else:
    # caso o estado civil não esteja no codigo, nãi vai ser reconhecido
    print("Estado civil inválido")