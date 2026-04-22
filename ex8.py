alunos = []

def listar():
    if len(alunos) == 0:
        print('Nenhum aluno cadastrado')
    else:
        for i, nome in enumerate(alunos, 1):
            print(f'{i}. {nome}')

def cadastrar():
    nome = input('Digite o nome do aluno: ')
    alunos.append(nome)
    print('Aluno cadastrado com sucesso')

def remover():
    if len(alunos) == 0:
        print('Nenhum aluno cadastrado')
    else:
        listar()

        pessoa = input('Digite o nome do aluno que deseja remover: ')

        if pessoa in alunos:
            alunos.remove(pessoa)
            print('Aluno removido com sucesso!')
        else:
            print('Aluno não encontrado')

def menu():
    while True:
        print ('--- Menu de interação ---\n')
        print ('1- Cadastro de Alunos\n2- Remover\n3- Listar\n4- Sair')
        opcao = int(input('\nDigite a opção desejada: '))

        if opcao == 1:
            cadastrar()
        elif opcao == 2:
            remover()
        elif opcao == 3:
            listar()
        elif opcao == 4:
            print('Até a proxima!')
            break
        else:
            print('Digite uma opção válida')

menu()