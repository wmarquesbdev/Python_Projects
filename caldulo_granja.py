def calcular_custo_tecfrango():
  print('Sistema de Custo de Anéis - Granja TecFrango')
  
  quantidade_frangos = int(input('Digite a quantidade total de frangos na granja: '))
  
  custo_anel_chip = 4.00
  custo_anel_alimento = 3.50
  
  custo_por_frango = (1*custo_anel_chip)+(2*custo_anel_alimento)
  custo_total_granja = custo_por_frango*quantidade_frangos
  
  print(f'''
1 Anel chip (id): R${custo_anel_chip}
2 Anéis alimento: R$ {2*custo_anel_alimento}

Quantidade de frangos: {quantidade_frangos}
Gasto total da granja: R${custo_total_granja}
''')
  
calcular_custo_tecfrango()