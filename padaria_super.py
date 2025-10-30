def calcular_arrecadacao_padaria():
    print('Padaria Super Pão - Fechamento do Dia')
    
    qtd_paes = int(input('Quantidade de pães franceses vendidos: '))
    qtd_broas = int(input('Quantidade de broas vendidas: '))
    
    total_paes = qtd_paes * 1.00
    total_broas = qtd_broas * 3.50
    
    total_arrecadado = total_paes + total_broas
    valor_poupanca = total_arrecadado * 0.10
    
    print(f'\nTotal Arrecadado: R$ {total_arrecadado:.2f}')
    print(f'Valor para Poupança (10%): R$ {valor_poupanca:.2f}')
    
calcular_arrecadacao_padaria()