#-987654321
#0123456789

variavel = "olá mundo"
print(variavel[4:])

variavel = "olá mundo"
print(variavel[4:8]) #final omitido então o 8 caractere não vai ser mostrado

variavel = "olá mundo"
print(variavel[0:5])

variavel = "olá mundo"
print(variavel[:5])
#mesma coisa

variavel = "olá mundo"
print(variavel[-8:-2])

#len

variavel = "olá mundo"
print(len(variavel))

variavel = "olá mundo"
print(len(variavel[6]))

variavel = "olá mundo"
print(variavel[0:len(variavel):1]) #ou print(variavel[0:9:1])

variavel = "olá mundo"
print(variavel[0:len(variavel):2])

variavel = "olá mundo"
print(variavel[::-1])

algo = input("Digite algo: ")
print(algo[::-1]) #ou print(algo[-1:-10:-1])