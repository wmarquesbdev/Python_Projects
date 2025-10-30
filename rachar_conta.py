def rachar_conta_bar():
    print('Divisão da Conta do Bar')
    
    valor_total = float(input('Digite o valor total da conta: R$'))
    
    valor_base = int(valor_total / 3)
    
    pago_maria = float(valor_base)
    pago_gabriel = float(valor_base)
    pago_willian = valor_total - pago_maria - pago_gabriel
    
    print(f'''
--- Divisão da Conta ---
Maria paga: R$ {pago_maria:.2f}
Gabriel paga: R$ {pago_gabriel:.2f}
Willian paga: R$ {pago_willian:.2f}
''')

rachar_conta_bar()