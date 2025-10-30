def calcular_salario_comissao():
  print('Sistema de Cálculo de Salário com Comissão')
  
  salario_fixo = float(input('Digite o salário fixo do funcionário: '))
  valor_vendas = float(input('Digite o valor total das vendas: '))
  
  percentual_comissao = 0.04 
  
  valor_comissao = valor_vendas * percentual_comissao
  salario_final = salario_fixo + valor_comissao
  
  print(f'''
Salário fixo: R${salario_fixo}
Valor das vendas: R${valor_vendas} 

Valor da comissão: R${valor_comissao}
Salário final: {salario_final}    
''')
  
calcular_salario_comissao()