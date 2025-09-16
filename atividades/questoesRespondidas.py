print("Helllo World!")

idade = float(input("Digite sua idade: "))

if idade > 0 and idade < 12:
    print("você é criança ".format(idade))
elif idade >= 12 and idade < 18:
    print("você é adolescente")
elif idade >= 18 and idade < 60:
    print("você é adulto")
elif idade >= 60 and idade < 100:
    print("você é idoso")
else:
    print("Que idade é essa?")

# match idade:
#     case 5:
#         print("criança", idade)
#     case 15:
#         print("adolescente", idade)
#     case 18:
#         print("maior de idade", idade)
#     case _:
#         print("Nem uma das opções.");