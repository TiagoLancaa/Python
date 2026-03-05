#Gerar senha e conferir se está totalmente correta, incluindo:
#Maiúsculas e minúsculas
#Espaços e simbolos


chave = input("Digite a sua senha: ")

senha = ''

for letra in chave: 
    if letra in "Aa": senha = senha + '1'
    elif letra in "Ee": senha = senha + '2'
    elif letra in 'Oo': senha = senha + '3'
    elif letra in 'Uu': senha = senha + '4'
    elif letra in 'Ss': senha = senha + '@'
    elif letra in 'Cc': senha = senha + '&'
    elif letra in 'Rr': senha = senha + '*'
    elif letra in 'Yy': senha = senha + '#'
    else: senha = senha + letra

print(senha)

