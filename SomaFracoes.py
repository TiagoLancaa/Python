
Num = int(input('Digite o numerador inicial: '))
NumR = int(input('Digite a razao do numerador: '))
Div = int(input('Digite o divisor inicial: '))
DivR = int(input('Digite a razao do divisor: '))
termos = int(input('Digite quantos termos: '))

Soma = 0

for i in range(termos):
    Soma += Num / Div
    Num += NumR
    Div += DivR

print(f'Soma das fracoes eh: {Soma}')