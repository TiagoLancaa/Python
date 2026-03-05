from random import choice

jogador_vitorias = 0
maq_vitorias = 0

def Opcao_Jogador():
    jogador = input('Escolha Pedra, Papel ou Tesoura: ')
    jogador.lower()

    if jogador == 'pedra':
        return jogador
    elif jogador == 'papel':
        return jogador
    elif jogador == 'tesoura':
        return jogador
    else:
        print('Opcao inválida. Tente novamente\n')
        Opcao_Jogador()


def Opcao_Maquina():
    maq = choice(['pedra', 'papel', 'tesoura'])
    return maq

while True:

    print('-'*30)

    jogador = Opcao_Jogador()
    maq = Opcao_Maquina()

    print('-'*30)

    if (jogador == 'pedra' and maq == 'tesoura') \
        or (jogador == 'papel') and (maq == 'pedra') \
            or jogador == 'tesoura' and (maq == 'papel'):
        print(f'Jogador escolheu {jogador} e a Máquina escolheu {maq}.')
        print( 'Você Ganhou!')
        jogador_vitorias += 1
    elif jogador == maq:
        print(f'Jogador escolheu {jogador} e a Máquina escolheu {maq}.')
        print( 'Empate!')
    else:
        print(f'Jogador escolheu {jogador} e a Máquina escolheu {maq}.')
        print( 'Você Perdeu!')
        maq_vitorias += 1

    print('-'*30)

    print(f'Vitorias do Jogador: {jogador_vitorias}')
    print(f'Vitorias da Máquina: {maq_vitorias}')

    print('-'*30)

    jogador = input("Voce quer jogar novamente?")
    if jogador in ['SIM', 'sim', 'Sim', 's', 'S']:
        pass
    elif jogador in ['NAO', 'nao', 'Nao', 'n', 'N']:
        break
    else:
        break