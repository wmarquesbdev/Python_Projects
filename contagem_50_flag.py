def contar_numero_50_flag():
    print('Contador do Número 50 (Pare com 0)')
    
    qtd_50 = 0
    while True:
        num = int(input('Digite um número (ou 0 para parar): '))
        if num == 0:
            break
        
        if num == 50:
            qtd_50 += 1
            
    print(f'\nO número 50 foi informado: {qtd_50} vez(es)')

contar_numero_50_flag()