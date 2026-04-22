senha = input('Digite sua senha: ')

while True:
    if senha != '123456':
        senha = input('Senha incorreta, tente novamente: ')
    else:
        print('Acesso liberado')
        break