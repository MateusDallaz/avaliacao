produto = None
desconto = 0


def aplicar_desconto():
    contador = 0
    
    while contador <= 2:
        produto = input('Digite o nome do produto: ')
        preco = float(input('Digite o valor do produto: '))
        desconto = int(input('Digite a porcentagem de desconto: '))
        contador += 1  

        porcentagem = preco * (desconto/100)
        valor = preco - porcentagem 
        
        print(f'Produto:  {produto}  |  Valor: R$:{preco}  |  Desconto: {desconto}%  |  Valor final: R$:{valor:.2f}')


aplicar_desconto()
