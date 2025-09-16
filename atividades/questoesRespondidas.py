# QUESTAO 1
num = int(input("primeiro numero: "))
num2 = int(input("segundo numero: "))
print(num+num2)

# QUESTAO 2
numero = input(input("numero: "))
print(numero*2)

# QUESTAO 3
nume = int(input("Num1: "))
nume2 = int(input("Num2: "))
print(nume*nume2)

# QUESTAO 4
idade = int(input("idade: "))
if idade >= 18:
    print("Maior de 18 anos ou mais")
else:
    print("menor de idade")
    
# QUESTAO 5
num5 = int(input("numero interio: "))
if num5 >0:
    print("Positivo")
elif num5<0:
    print("negativo")
else:
    print("é Zero")
    
# QUESTAO 6
num6 = int(input("diga: "))
if num6 % 2 == 0:
    print("par")
else:
    print("impar")
    
# QUESTAO 7
letra = input("digite: ")

match letra:
    case "a":
        print("é a")
    case "e":
        print("é e")
    case "i":
        print("é e")
    case "o":
        print("é e")
    case "u":
        print("é e")
    case _:
        print("não é vogal minúscula")

# QUESTAO 8
lernum = float(input("digite o numero: "))
i=0
while lernum >0:
    i = i + 1
    print(i)
    lernum = lernum -1
    
# QUESTAO 9
num9 = int(input("Numero 9: "))
for i in range(1, 11):
    print(i*num9)
    
#QUESTAO 10
for i in range(1, 11):
    print(i)

#QUESTAO 11
numZ1 = int(input("num1: "))
numZ2 = int(input("num2: "))

if numZ1 > numZ2:
    print(numZ1, "é maior")
elif numZ2 > numZ1:
    print(numZ2, "é maior")
else: 
    print("são iguais")

#QUESTAO 12 

numZ1 = float(input("num1: "))
numZ2 = float(input("num2: "))
numZ3 = float(input("num3: "))

if (numZ1 > numZ2) and (numZ1 > numZ3):
    print(numZ1, "é maior")
elif (numZ2 > numZ1) and (numZ2 > numZ3):
    print(numZ2, "é maior")
elif (numZ3 > numZ1) and (numZ3 > numZ2):
    print(numZ3, "é maior")
else: 
    print("são iguais")

# QUESTAO 13
lernumZ = int(input("diga o numero: "))

if lernumZ > 10 and lernumZ < 20:
    print("esta entre 10 e 20")
else: 
    print("não faz parte do intervalo")

# QUESTAO 14
numZ1 = float(input("num1: "))
numZ2 = float(input("num2: "))
numZ3 = float(input("num3: "))
numZ4 = float(input("num4: "))
numZ5 = float(input("num5: "))

media = (numZ1+numZ2+numZ3+numZ4+numZ5)/5
print(media)

#QUESTAO 15 
leituradenum = int(input()) 
fatorial = leituradenum 
for i in range(1, leituradenum):    
    fatorial = fatorial * i
print(fatorial) 

#QUESTAO 16
for i in range(1, 51):
    print(i)

# QUESTAO 17
sao = 0
n=0
while n<10:
    numwe = int(input("diga: "))
    if numwe >=0:
        sao = sao +1
    n=n+1
print(sao)

#QUESTAO 18
cont = 0
caracter = ''
while caracter != 'x':
    caracter = input("letra: ")
    cont = cont +1
print(cont)

# QUESTAO 19
letra19 = input("digte:")

if letra19 >= 'a' and letra19 <= 'z':
    print("minuscula")
elif letra19 >= 'A' and letra19 <= 'Z':
    print("maiuscula")
elif letra19 >= '1' and letra19 <= '9':
    print("digito")
else:
    print("outro!")

#QUESTAO 20

letra20 = input("digte:")

match letra20:
    case '+':
        print("mais +")
    case '-':
        print("menos -")
    case '*':
        print("multiplicação *")
    case '/':
        print("divisao /")
    case _:
        print("nao faz parte dos simbolos matematicos")


#QUESTAO 21
soma = 0
num = 1
while num != 0:
    num = int(input("digite numero:"))
    soma = soma + num
        
print(soma)


#QUESTAO 22
num = int(input("numero: "))
for i in range(1, num):
    match i:
        case 1:
            print("*")
        case 2:
            print("*")
        case 3:
            print("*")
        case 1:
            print("*")

#QUESTAO 23
numero1 = int(input("numero 1: "))
numero2 = int(input("numero 2: "))
operacao = input("operação: ")

match operacao:
    case "+":
        print(numero1 + numero2)
    case "*":
        print(numero1 * numero2)
    case "-":
        print(numero1 - numero2)
    case "/":
        print(numero1 / numero2)
    case _:
        print("OPERAÇÃO ERRADA!")

#QUESTAO 24
numeroZ = int(input("Numero inteiro: "))
anterior = 0
proximo = 0

for i in range(numeroZ):
    proximo = proximo + anterior
    anterior = proximo - anterior
    
    if(proximo == 0):
        proximo = proximo +1
    print(anterior+proximo)



#QUESTAO 25
numeroInt = int(input("palindromo? "))
num_str = str(numeroInt)
qtd_digitos = len(num_str)

if num_str == num_str[::-1]:
    print("Palíndromo")
else:
    print("Não")


#QUESTAO 26
idades = 0
cont = 0
lerIdade = int(input("Sua idade: "))
while lerIdade >= 0:
    cont = cont +1
    idades =  idades+lerIdade
    lerIdade = int(input("Sua idade: "))

print("Média das idades: ", idades/cont)


#QUESTAO 27
def isParOrImpar(numero):
    if numero % 2 == 0:
        print("Par")
    else:
        print("Impar")
def isPrimo(numero):
    if numero < 2:
        print("Não é Primo!")
        return
    for i in range(2, int(numero**0.5) +1):
        if numero % i == 0:
            print("Não é Primo!")
            return
    print(f"{numero} é Primo")
    
def fatorial(numero):
    fat = 1
    for i in range(1, numero+1):
        fat *= i
    print(f"Fatorial de {numero}! é {fat}")
    

print("\nMENU:\n(a) PAR ou Ímpar\n(b) Primo\n(c) Fatorial\n(d) Sair\n")
opcao = input("Escolha a opção desejada: ")

while opcao != 'd':
    match opcao:
        case 'a':
            numero = int(input("Numero: "))
            isParOrImpar(numero)
            break
        case 'b':
            numero = int(input("Numero: "))
            isPrimo(numero)
            break
        case 'c':
            numero = int(input("Numero: "))
            fatorial(numero)
            break
        case _:
            print("Selecionou uma opçãp errada!")
            break




#QUESTAO 28
valor = float(input("Digite o valor do saque: "))

notas = [100.00, 50.00, 20.00, 10.00, 5.00, 2.00]

for nota in notas:
    quantidade = valor // nota   
    valor = valor % nota
    
    if quantidade > 0:
        print(f"{int(quantidade)} nota(s) de R$ {nota}")            


#QUESTAO 29
import random 

numero = random.randrange(1, 101)

seuNum = int(input("Seu número: "))

while seuNum != -1:
    if numero == seuNum:
        print("Igual, acertouu!")
        break
    else:
        print("Diferente, errouu!")
        seuNum = int(input("Seu número: "))


#QUESTAO 30
letras = 0
digitos = 0
simbolos = 0

for i in range(10):
    caracter = input("caracter: ")
    if caracter >= 'a' and caracter <= 'z':
        letras +=1
    elif caracter >= 'A' and caracter <= 'Z':
       letras +=1
    elif caracter >= '1' and caracter <= '9':
        digitos +=1
    else:
        simbolos +=1
    
print(f"são {letras} letras, {digitos} digitos e  {simbolos} simbolos")

