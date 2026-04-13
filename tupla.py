'''tupla = (1, 2, 3, 3, 2, 1, 4, 5, 6, 7, 4, 3, 2)

tupla2 = ("um", 2, "tres", True, 9)'''

'''print(tupla2[2]) #printa um indice da tupla

print(tupla2[2 : 5]) #printa indices entre as posicoes


print(len(tupla)) #conta o tamanho da lista/tupla]

print(tupla.index(7)) #retorna o indice/posicao na lista

print(tupla.count(2))'''


'''tupla[0]= "novo valor"
tupla.append(5)                            #NAO SE UTILIZA EM TUPLA, POIS É IMUTAVEL
tupla.pop()
tupla.remove(2)'''

'''z = set() #nao armezena valores repetidos

z.add(1) #adiciona um valor ao conjunto
z.add(2)
print(z)

z.add(1)
print(z) #nao funciona, apenas numeros diferentes


dicionario = {"carro":"onix" , "moto":"cpx"}

di2 = {"chave1":123, "chave2":[12,23,33], "chave3":{"celular", "carregador", "capa"}}

print(dicionario["moto"])

animal = {}

animal["ave"] = "pombo"

print(animal)

print(dicionario.keys()) #printa as chaves
print(dicionario.values()) #printa os valores das chaves'''






ddd = int(input("digite um ddd"))

tabela = {
    61: "Brasilia",
    71: "Salvador",
    11: "Sao Paulo",
    21: "Rio de Janeiro",
    32: "Juiz de Fora",
    19: "Campinas",
    27: "Vitoria",
    31: "Belo Horizonte"
}

if ddd in tabela:
    print(tabela[ddd])
else:
    print("ddd nao esta na tabela")