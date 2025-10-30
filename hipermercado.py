def gerar_cupom_fiscal_carnes():
    print('Hipermercado Tabajara - Cupom Fiscal')
    
    print('Tipos: 1-File Duplo | 2-Alcatra | 3-Picanha')
    tipo_carne = int(input('Digite o código da carne: '))
    qtd_kg = float(input('Digite a quantidade (Kg): '))
    
    print('Pagamento: 1-Cartão Tabajara | 2-Outro')
    tipo_pagamento = int(input('Digite o código do pagamento: '))

    if tipo_carne == 1:
        nome_carne = "File Duplo"
        if qtd_kg <= 5:
            preco_kg = 34.90
        else:
            preco_kg = 35.80
    elif tipo_carne == 2:
        nome_carne = "Alcatra"
        if qtd_kg <= 5:
            preco_kg = 44.90
        else:
            preco_kg = 46.80
    elif tipo_carne == 3:
        nome_carne = "Picanha"
        if qtd_kg <= 5:
            preco_kg = 66.90
        else:
            preco_kg = 67.80
    else:
        print('Tipo de carne inválido.')
        return

    preco_total = qtd_kg * preco_kg
    
    if tipo_pagamento == 1:
        nome_pagamento = "Cartão Tabajara"
        desconto = preco_total * 0.05
    else:
        nome_pagamento = "Outro"
        desconto = 0.0

    valor_a_pagar = preco_total - desconto
    
    print(f'''
--- Cupom Fiscal ---
Tipo de Carne: {nome_carne}
Quantidade: {qtd_kg:.2f} Kg
Preço Total: R$ {preco_total:.2f}
Tipo de Pagamento: {nome_pagamento}
Valor do Desconto: R$ {desconto:.2f}
Valor a Pagar: R$ {valor_a_pagar:.2f}
''')

gerar_cupom_fiscal_carnes()