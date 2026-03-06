print("\n")
print("Seja bem vindo à calculadora")
print("\n")

print("Você quer realizar qual tipo de cálculo?")

print("(1) Adição (2) Subtração (3) Multiplicação (4) Divisão")

calculoEscolhido = int(input("Por favor, selecione o tipo de cálculo: "))
if (calculoEscolhido == 1):
    print("Você escolheu fazer uma adição")
elif (calculoEscolhido == 2):
    print("Você escolheu fazer uma subtração")
elif (calculoEscolhido == 3):
    print("Você escolheu fazer uma multiplicação")
elif (calculoEscolhido == 4):
    print("Você escolheu fazer uma divisão")
elif(calculoEscolhido is not 1 or calculoEscolhido is not 2 or calculoEscolhido is not 3 or calculoEscolhido is not 4):
    print("Por favor, digite um valor válido.")
