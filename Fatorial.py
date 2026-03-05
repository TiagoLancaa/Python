#Achar o fatorial de um numero

n = int(input('Digite um numero: '))

fat = 1


if n < 0: print('Nao existe fatorial de numero negativo')
elif n == 0: print(f'Fatorial de {n} eh 1')
else:
    for i in range(1, n + 1):
        fat *= i

print(f'{n}! = {fat}')