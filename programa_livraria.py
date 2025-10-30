def calcular_pontos_brinde_livraria():
    print('Programa de Fidelidade - Livraria')
    
    qtd_livros = int(input('Digite a quantidade de livros comprados: '))
    
    if qtd_livros == 0:
        pontos = 0
    elif qtd_livros == 1:
        pontos = 5
    elif qtd_livros == 2:
        pontos = 15
    elif qtd_livros == 3:
        pontos = 30
    else:
        pontos = 60
        
    brinde = "Sem brinde disponível para esta pontuação."
    
    if 20 <= pontos <= 30:
        brinde = "Uma Eco Bag OU Caneta personalizada"
    elif 35 <= pontos <= 60:
        brinde = "Um Livro (R$30,00) OU Luminária de cabeceira"
    elif pontos > 65:
        brinde = "2 Livros (R$100,00) OU Power bank"
        
    print(f'''
--- Pontuação e Brindes ---
Pontos Ganhos: {pontos}
Brinde: {brinde}
''')

calcular_pontos_brinde_livraria()