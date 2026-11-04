print('--- Bem-Vindo a Loja de marmitas do Anderson Tavares  ---------')
print('--------------------Cardápio-----------------------------------')
print('----- Tamanho | Bife Acebolado (BA) | Filé de Frango (FF) -----')
print('-----    P    |      R$ 16.00       |      R$ 15.00       -----')
print('-----    M    |      R$ 18.00       |      R$ 17.00       -----')
print('-----    G    |      R$ 22.00       |      R$ 21.00       -----')
print('---------------------------------------------------------------')

total_pedido = 0

while True:
    # Input do sabor, com .upper() para letras aceitar letra minuscula
    produto = input('Digite o sabor desejado (BA/FF): ').upper()

    # Verificar se o sabor é valido
    if produto != 'BA' and produto != 'FF':
        print('Sabor inválido. Tente novamente.')
        continue

    # Input do tamanho, com .upper() para letras aceitar letra minuscula
    tamanho = input('Digite o tamanho desejado (P/M/G): ').upper()
    # Verifica se o tamanho é valido.
    if tamanho != 'P' and tamanho != 'M' and tamanho != 'G':
        print('Tamanho inválido. Tente novamente.')
        continue

    # Definindo o nome do sabor e o valor do item com base no produto e tamanho
    if produto == 'BA':
        nome_sabor = "Bife Acebolado" # para saber qual o sabor escolhido do usuario
        if tamanho == 'P':
            valor_item = 16
        elif tamanho == 'M':
            valor_item = 18
        else: # # se não for P e Nem M só pode ser G
            valor_item = 22
    else: # FF
        nome_sabor = "Filé de Frango" # para saber qual o sabor escolhido do usuario
        if tamanho == 'P':
            valor_item = 15
        elif tamanho == 'M':
            valor_item = 17
        else: # # se não for P e Nem M só pode ser G
            valor_item = 21

    # Acumulação do valor do pedido
    total_pedido += valor_item # o mesmo que total_pedido = total_pedido + valor_final

    #apresentar o item escolhido, tamanho e o valor
    print(f'Você pediu um {nome_sabor} de tamanho {tamanho} no valor de R${valor_item:.2f}')

    #caso o usuario queira pedir mais itens
    mais_pedidos = input('Deseja pedir algo a mais ? (S/N): ')
    # Verifica se o usuario digitou S ou N
    if mais_pedidos.upper() != 'S':
        break # se não for S, sai do loop

# Exibe o valor total do pedido
print(f'O valor total do seu pedido é de R${total_pedido:.2f}')
