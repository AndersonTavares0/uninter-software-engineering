#Mensagem de Boas Vindas
print('Bem-Vindo a Loja do Anderson Tavares')

#Input do valordoPedido e da quantidade de Parcelas
valorPedido = float(input('Entre com o valor do pedido: '))
quantidadeParcela = int(input('Entre com a quantidade de parcelas: '))

#zerar o valor da variavel juros
juros = 0

#Juros Pela quantidade de Parcelamento
if quantidadeParcela < 4:
    juros = 0.0 # 0 / 100
elif 4 <= quantidadeParcela < 6:
    juros = 0.04  #4 / 100
elif 6 <= quantidadeParcela < 9:
    juros = 0.08 # 8 / 100
elif 9 <= quantidadeParcela < 13:
    juros = 0.16 # 16 / 100
else:
    juros = 0.32 # 32 / 100

#calculo das do valor das Parcelas
valorDaParcela = valorPedido * (1 + juros) / quantidadeParcela
#calculo do valor total Parcelado
valorTotalParcelado = valorDaParcela * quantidadeParcela

#F-strings dos print para a saída de console
saidaValorParcela = f'O Valor Total das parcelas é de:R$ {valorDaParcela:.2f}'
saidaTotalParcelado = f'O Valor Total Parcelado é de:R$ {valorTotalParcelado:.2f}'

#saída do Console dos F-strings
print(saidaValorParcela)
print(saidaTotalParcelado)
 
