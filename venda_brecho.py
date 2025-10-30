def calcular_preco_venda_brecho():
    print('Sistema de Precificação - Brechó')
    
    preco_aquisicao = float(input('Digite o valor de aquisição do produto: R$'))
    
    if preco_aquisicao < 50.00:
        percentual_lucro = 0.45
        texto_lucro = "45%"
    else:
        percentual_lucro = 0.30
        texto_lucro = "30%"
        
    valor_lucro = preco_aquisicao * percentual_lucro
    preco_venda = preco_aquisicao + valor_lucro
    
    print(f'''
Preço de Aquisição: R$ {preco_aquisicao}
Lucro Aplicado: {texto_lucro}

Valor de Venda: R$ {preco_venda}
''')

calcular_preco_venda_brecho()