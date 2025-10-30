def converter_dolar_real():
    print('Conversor Dólar -> Real')
    
    valor_dolar = float(input('Digite o valor em dólar (US$): '))
    cotacao = float(input('Digite a cotação do dólar (R$): '))
    
    valor_real = valor_dolar * cotacao
    
    print(f'\nValor em Reais: R$ {valor_real:.2f}')

converter_dolar_real()