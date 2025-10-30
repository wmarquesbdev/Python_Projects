def contar_impares_flag():
    print('Contador de Ímpares (Pare com -999)')
    
    qtd_impares = 0
    while True:
        num = int(input('Digite um número (ou -999 para parar): '))
        if num == -999:
            break
        
        if num % 2 != 0:
            qtd_impares += 1
            
    print(f'\nQuantidade de números ímpares: {qtd_impares}')

contar_impares_flag()