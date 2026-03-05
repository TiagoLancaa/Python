#Escreva um programa que leia 5 valores e encontre o maior e o menor deles. Mostre o
#resultado.

n = int(input())

maior = n
menor = n

for i in range(4):
    n = int(input())
    if menor > n: menor = n
    if maior < n: maior = n

print(f'Maior numero: {maior}')
print(f'Menor numero: {menor}')