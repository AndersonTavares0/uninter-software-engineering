# variáveis globais
funcionarios = []
id_funcionario = 1000 # contador do último usuário cadastrado, começa com 1000 sendo o meu RU

#Função de cadastro de funcionários, recebendo o id do funcionário como parâmetro
def cadastrar_funcionario(id):
    print('-'*30,'MENU CADASTRAR FUNCIONÁRIO','-'* 30)
    print(f'ID DO FUNCIONARIO: {id}')
    nome = input('Por Favor, entre com o nome do Funcionário: ')
    setor = input('Por Favor, entre com o setor do Funcionário: ')
    salario = float(input('Por Favor, entre com o salário do Funcionário: '))
    # armazena os dados do funcionário em um dicionário
    dicionario_funcionario = {
                              'id': id,
                              'nome': nome,
                              'setor': setor,
                              'salario': salario
                              }
    # adiciona a cópia do dicionário de funcionário na lista de funcionários
    funcionarios.append(dicionario_funcionario.copy())

# função de consulta de funcionários, com print de todos os funcionários cadastrados
def consultar_funcionario():
    print('-'*30,'MENU CONSULTAR FUNCIONÁRIO ','-'* 30)
    while True:
        print('-' * 80)
        opcao_consulta = input('Escolha a opção desejada: \n' +
                                '1 - Consultar Todos os Funcionários\n' +
                                '2 - Consultar Funcionário por ID\n' +
                                '3 - Consultar Funcionário por SETOR\n' +
                                '4 - Retornar\n' +
                                '>> '
                               )
        if opcao_consulta == '1': # consulta todos os funcionários
            for funcionario in funcionarios: # percorre a lista de funcionários
                print('-'*20)
                for chave, valor in funcionario.items():
                    print(f'{chave}: {valor}')
        elif opcao_consulta == '2': # consulta funcionário por ID
            opcao_escolhida = int (input('Entre com o ID do funcionário: '))
            for funcionario in funcionarios:
                if funcionario['id'] == opcao_escolhida:
                    print('-'*20)
                    for chave, valor in funcionario.items():
                        print(f'{chave}: {valor}')
                    print('-'*20)
        elif opcao_consulta == '3': # consulta funcionário por setor
            opcao_escolhida = input('Entre com o setor do funcionário: ')
            for funcionario in funcionarios:
                if funcionario['setor'] == opcao_escolhida:
                    print('-'*20)
                    for chave, valor in funcionario.items():
                        print(f'{chave}: {valor}')
                    print('-'*20)
        elif opcao_consulta == '4': # sai da função e retorna para o código principal
            return
        else: # Caso tenha digitado algo diferente das opções, volta para o início do loop
            print('Opção inválida, tente novamente.')
            continue

# Função para remover funcionário, usando o id do funcionário a ser removido
def remover_funcionario():
    print('-'*30,'MENU DE REMOVER FUNCIONARIO','-'* 30)
    while True:
            id_para_remover = int(input('Entre com o ID do funcionário a ser removido: '))
            for funcionario in funcionarios:
                if funcionario['id'] == id_para_remover:
                    funcionarios.remove(funcionario)
                    print('Funcionário Removido com sucesso!')
            else: # Se não encontrar o ID, essa parte vai volta para o início do loop até achar
                print('ID inválido, Tente novamente.')
                continue
# MAIN
print(' '*20, 'BEM VINDO A EMPRESA DO ANDERSON TAVARES' )
while True:
    print('-'*80)
    print('-'*35, 'MENU PRINCIPAL','-'*35)
    opcao = input ('Escolha a opção desejada: \n' +
                    '1 - Cadastrar Funcionário\n' +
                    '2 - Consultar Funcionário\n' +
                    '3 - Remover Funcionário\n' +
                    '4 - Sair\n' +
                    '>> '
                   )
    if opcao == '1': # opção de cadastrar funcionário
        cadastrar_funcionario(id_funcionario) #Primeiro Cadastra o ID atual, somente depois vai adicionar mais 1 ao contador
        id_funcionario += 1 # adiciona 1 ao contador de ID do funcionário
    elif opcao == '2': # opção de consultar funcionário
        consultar_funcionario()
    elif opcao == '3': # opção de remover funcionário
        remover_funcionario()
    elif opcao == '4': # opção de sair do programa, caso seja escolhida vai terminar o loop e sair do programa
        break
    else: # Caso tenha digitado algo diferente das opções, volta para o início do loop
        print('Opção inválida. Tente Novamente')
        continue 
