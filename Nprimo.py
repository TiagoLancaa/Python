#Descobrir se um numero é primo


n = int(input('Digite um numero: '))

aux = 0

if n > 1:
    for i in range(1, n + 1):
        if n % i == 0: 
            aux += 1
    if aux == 2: print(f'{n} eh primo')
    else: print(f'{n} nao eh primo')
else: print('numero menor ou igual a 1 nao eh primo')


