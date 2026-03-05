#Jogo da advinhação

numero = 9
palpite = 8

while bool(palpite) is True:
    print('Qual o numero correto? ')
    palpite = int(input())
    if palpite == numero:
        print('Voce acertou!')
        break
    else:
        print('Voce errou!')
else:
    print('Erro')

#print(bool(palpite))