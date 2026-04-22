idade = int(input('Digite sua idade: '))
def classificar_idade():
    if idade <= 12:
        print('Você ainda é criança')
    elif 13 <= idade <= 17:
        print('Você é adolecente')
    elif 18 <= idade <= 59:
        print('Você é adulto')
    else:
        print('Você é idoso')

classificar_idade()