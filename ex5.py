presentes = []
contador = 0

while contador <= 4:
    item = input('Cadastre um item: ')
    presentes.append(item)
    contador += 1

print('\nLista de Presentes:')
for i, item in enumerate(presentes, start = 1):
    print(f'{i} - {item}')

print(f'\nVocê cadastrou um total de {contador} presentes')