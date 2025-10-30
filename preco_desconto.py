def calcular_preco_desconto():
  print('Sistema de Cálculo de Desconto')
  
  preco_original = float(input('Digite o preço original do produto: '))
  
  percentual_desconto = 0.10
  
  valor_desconto = preco_original * percentual_desconto
  preco_novo = preco_original - valor_desconto
  
  print(f'''
Preço original: R${preco_original}
Valor do desconto: R${valor_desconto}
Novo preço (10% off): R${preco_novo}     
''')
  
  calcular_preco_desconto()