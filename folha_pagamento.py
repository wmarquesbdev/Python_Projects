def calcular_folha_pagamento():
  print('folha de Cálculo de Folha de Pagamento')
        
  valor_hora = float(input('Digite o valor que ganha por hora de trabalho: R$'))
  horas_trabalhadas = float(input('Digite a quantidade de horas trabalhadas no mês: '))
  
  salario_bruto = valor_hora * horas_trabalhadas
  
  if salario_bruto <= 900:
    percentual_ir = 0
  elif salario_bruto <= 1500:
    percentual_ir = 5
  elif salario_bruto <= 2500:
    percentual_ir = 10
  else:
    percentual_ir = 20
    
  valor_ir = salario_bruto * (percentual_ir / 100)
  valor_sindicato = salario_bruto * 0.03
  valor_fgts = salario_bruto * 0.11
  total_descontos = valor_ir + valor_sindicato
  salario_liquido = salario_bruto - total_descontos
  
  print(f'''
Salário bruto: R${salario_bruto}
- Imposto de renda: R${valor_ir}
- sindicato (3%): R${valor_fgts}
FGTS (11%): R${valor_fgts}
Total de descontos: R${total_descontos}
Salário líquido: R${salario_liquido}
''')
  
calcular_folha_pagamento()