#Fundamentos básicos de Tupla em Python
#Uma Tupla é uma estrutura de dados que armazena uma coleção de valores de forma organizada e imputável
#Muito semelhante a tudo de lista
#Se usa Parênteses para a Tupla


t1 = ('Tiago', 'Rodrigo', 'Gustavo')
t2 = ('Vinicius', 'Caio')
print(f'Tupla 1: {t1}')
print(f'Tupla 2: {t2}')

#Como uma Tupla é Imutável, para unir as duas, é necessário transforma-las em lista.

l1 = list(t1)
l2 = list(t2)

l3 = l1 + l2
print(f'Lista 3: {l3}')

#Agora podemos transforma-las novamente em Tupla.

t3 = tuple(l3)
print(f'Tupla 3: {t3}')

#Observação: Perceba que sempre que impresso uma Lista, se tem Colchetes[] e Tuplas, se tem Parênteses()