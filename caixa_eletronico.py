def simular_caixa_eletronico():
    print('Simulador de Caixa Eletrônico')
    
    valor = int(input('Digite o valor do saque (R$10 a R$600): '))
    
    if 10 <= valor <= 600:
        valor_restante = valor
        
        notas_100 = valor_restante // 100
        valor_restante = valor_restante % 100
        
        notas_50 = valor_restante // 50
        valor_restante = valor_restante % 50
        
        notas_10 = valor_restante // 10
        valor_restante = valor_restante % 10
        
        notas_5 = valor_restante // 5
        valor_restante = valor_restante % 5
        
        notas_1 = valor_restante
        
        resultado = f'''
--- Detalhamento do Saque de R$ {valor} ---
Notas de R$100: {notas_100}
Notas de R$ 50: {notas_50}
Notas de R$ 10: {notas_10}
Notas de R$  5: {notas_5}
Notas de R$  1: {notas_1}
'''
    else:
        resultado = f'''
--- Erro ---
Valor inválido.
O saque deve ser entre R$10,00 e R$600,00.
'''

    print(resultado)

simular_caixa_eletronico()