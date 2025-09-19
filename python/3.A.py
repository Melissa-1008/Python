 
primeiroLado = int(input("Digite o primeiro lado: "))
segundoLado = int(input("Digite o segundo lado: "))
terceiroLado = int(input("Digite o terceiro lado: "))



if primeiroLado<segundoLado+terceiroLado and segundoLado<primeiroLado+terceiroLado and terceiroLado<segundoLado+primeiroLado:
    print("É possivel formar um triangulo \n")
    if primeiroLado==segundoLado and segundoLado==terceiroLado:
        print("É um triângulo equilátero.\n")

    elif primeiroLado==segundoLado or primeiroLado==terceiroLado or segundoLado==terceiroLado:
        print("É um triângulo isósceles.")
    else:
        print("Triângulo Escaleno")
else:
    print("Os valores informados não formam um triângulo.")


 
   