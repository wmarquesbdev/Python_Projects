def calcular_salario_restante_joao():
    print('Cálculo Salário João')
    
    salario = 1200.00
    c1 = 200.00
    c2 = 120.00
    multa = 0.02
    
    c1_com_multa = c1 + (c1 * multa)
    c2_com_multa = c2 + (c2 * multa)
    
    total_contas = c1_com_multa + c2_com_multa
    salario_restante = salario - total_contas
    
    print(f'Restará do salário de João: R$ {salario_restante:.2f}')
    
calcular_salario_restante_joao()