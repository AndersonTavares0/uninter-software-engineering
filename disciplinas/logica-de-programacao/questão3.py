print('Bem Vindo a Fábrica de Camisetas do Anderson Tavares')

# Função com print e input dos modelos, além dos seus valores.
def escolha_modelo():
    while True:
            print('-------------------------------------------------------------')
            print('MCS - Manga Curta Simples : ')
            print('MLS - Manga Longa Simples : ')
            print('MCE - Manga Curta com Estampa : ')
            print('MLE - Manga Longa com Estampa : ')
            modelo = input('Digite o modelo desejado: ').upper()  # utilizando .upper() para converter para letras maiusculas

            #valor dos modelos
            if modelo == 'MCS':
                return 'MCS', 1.8 #Preço manga Curta Simples e o retorno do modelo
            elif modelo == 'MLS':
                return 'MLS', 2.1 #Preço Manga Longa Simples e o retorno do modelo
            elif modelo == 'MCE':
                return 'MCE', 2.9 #Preço Manga Curta com Estampa e o retorno do modelo
            elif modelo == 'MLE':
                return 'MLE', 3.2 #Preço Manga Longa com Estampa e o retorno do modelo
            else:
                print('Modelo inválido. Por favor, digite um modelo válido (MCS/MLS/MCE/MLE).')

# Função com print e input das quantidades, além dos seus descontos por quantidade.
def num_camisetas():
    while True:
        try:
            print('-------------------------------------------------------------')
            quantidade = int(input('Digite o quantidade desejado, limite de 20000 (vinte mil) '))
            if not (1 <= quantidade <= 20000):
                print('Quantidade inválida. Por favor, digite um número entre 1 e 20000.')
                continue
            elif quantidade < 20:
                desconto = 0 # sem desconto
            elif quantidade < 200:
                desconto = 0.05 # 5 / 100
            elif quantidade < 2000:
                desconto =  0.07 # 7 / 100
            elif quantidade <= 20000:
                desconto =  0.12 # 12/100
            return quantidade, desconto # Retorna a quantidade e o desconto

        except ValueError:
            print("Quantidade inválida. Por favor, digite um número inteiro.")

# Função com print e input das quantidades, além dos seus descontos por quantidade.
def frete():
    while True:
        try:
            print('-------------------------------------------------------------')
            print('Escolha o tipo de Frete: ')
            print('1 - Frete por Transportadora - R$ 100.00 ')
            print('2 - Frete por Sedex - R$ 200.00 ')
            print('0 - Retirar pedido na Fábrica - Grátis ')
            frete = int(input('Digite o Frete desejado '))
            if frete == 1:
                return 100
            elif frete == 2:
                return 200
            elif frete == 0:
                return 0
        except ValueError:
            print("Frete inválida. Por favor, digite 1/2/0.")

#Chamada das funções
modelo_escolhido, valor_modelo = escolha_modelo()
quantidade, desconto = num_camisetas() # Recebe a quantidade e o desconto
valor_frete = frete()

#Calculo
subtotal = valor_modelo * quantidade
valor_do_desconto = subtotal * desconto
valor_total = (subtotal - valor_do_desconto) + valor_frete

#Saída para o Console com os print em f-string
print('-------------------------------------------------------------')
print(f'Modelo escolhido: {modelo_escolhido}')
print(f'Quantidade: {quantidade} un.')
print(f'Valor do desconto: R$ {valor_do_desconto:.2f}')
print(f'Valor do Frete: R$ {valor_frete:.2f}')
print(f'O valor Total de sua compra foi de: R$ {valor_total:.2f}')
