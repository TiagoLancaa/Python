#Fundamentos básicos de funcionamento de uma Lista em Python
#Uma lista é uma estrutura de dados que armazena uma coleção de valores de forma organizada e mutável
#Uma mesma lista pode conter tipos diferentes, exemplo: int, float, etc
#Se usa Colchetes [] para indicar que é uma lista


l1 = [1, 2, 3, 4]
print(f'Lista 1: {l1}')

l2 = ['chicago', 3, 2.5, 1]
print(f'Lista 2: {l2}')


l3 = l1 + l2 #Junção de 2 listas ou mais em uma terceira
print(f'Lista 3: {l3}')


print(l3[4]) #Para imprimir um elemento especifico da lista

print(l3[3:5]) #Imprime do 3 elemento até o fim - 1

print(l3[2:]) #Imprime do 2 elemento até o fim da lista

print(l3[:5]) #Imprime do começo até o 5 elemento da lista

print(l3[1:7:2]) #Imprime do 1 elemento até o 7 elemento, indo de 2 em 2


#len(lista): Retorna a quantidade de elementos de uma lista
#sum(lista): Retorna a soma de uma lista numerica
#max(lista): Retorna o valor maximo de uma lista
#min(lista): Retorna o valor minimo de uma lista

l4 = list(range(10)) #Cria uma lista vazia de 10 elementos
l4 = list('Curso de Python')
print(l4)

i = 9

if i in l4:
    print('Faz parte da Lista')

for x in range(len(l4)):
    print(x, l4[x])


l4.append(('Tiago')) #Append() adiciona um novo elemento na lista.
print(l4)

l4.insert(5, '1') #insert() adiciona um elemento em qualquer lugar da lista, e o que estava nesse lugar, passa para frente
print(l4)

l4.extend(['Rodrigo', 'Vitor']) #Extend() faz a mesma função de append, porém pode ser feito com mais de dois elementos ao mesmo tempo.
print(l4)

l4.pop() #Remove o ultimo elemento da lista, ou elemento especifico, usando pop(0) [exemplo]
print(l4)

l4.remove('Tiago') #Remove um elemento especifico da lista, onde os outros assumem o lugar
print(l4)

l4.sort() #Ordena numeros em ordem crescente e letras em ordem maiscula e alfabetica
print(l4)

l4.sort(key = str.lower) #Ordena letras em ordem alfabetica, independente se é maiscula ou minuscula.
print(l4)

l4.reverse() #Inverte a ordem da Lista
print(l4)



