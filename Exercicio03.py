#Implemente um programa que receba a idade de um nadador e imprima a sua
#categoria seguindo as regras:
#Infantil A: 5 - 7 anos
#Infantil B: 8 - 10 anos
#Juvenil A: 11 - 13 anos
#Juvenil B: 14 - 17 anos


idade = input('Digite a sua idade: ')

if int(idade) >= 5 and int(idade) <= 7:
    print('Sua categoria eh: Infantil A')
elif int(idade) >= 8 and int(idade) <= 10:
    print('Sua categoria eh: Infantil B')
elif int(idade) >= 11 and int(idade) <= 13:
    print('Sua categoria eh: Juvenil A')
elif int(idade) >= 14 and int(idade) <= 17:
    print('Sua categoria eh: Juvenil B')
else:
    print('Voce nao faz parte da turma de natacao')