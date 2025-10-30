def calcular_custo_viagem():
  print('Calculo de custo de viagem')
  
  distancia_viagem = float(input('Digite a distância da viagem em km: '))
  consumo_veiculo = float(input('Digite o consumo médio do veículo em km por litro: '))
  preco_litro = float(input('Digite o preço do litro do combustível em R$: '))
  
  litros_necessarios = distancia_viagem / consumo_veiculo
  custo_total = litros_necessarios * preco_litro
  
  print(f'''
Distância: {distancia_viagem}km
Custo estimado do combustível: {litros_necessarios:.2f}
Custo total: {custo_total}
''')
  
calcular_custo_viagem()