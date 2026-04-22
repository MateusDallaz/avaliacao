produto = input('Digite o nome do produto: ')
preco = float(input('Digite o valor unitario do produto: '))
estoque = int(input('Digite a quantidade de estoque do produto: '))

valorTotal = preco * estoque

print(f'Produto: {produto}  |  Preço unitário: {preco}  |  Quantidade em estoque: {estoque}  |  Valor em estoque {valorTotal:.2f}')
