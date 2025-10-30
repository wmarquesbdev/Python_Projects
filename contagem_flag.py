def contar_numeros_flag():
    print('Contador de Números (Pare com -1)')
    
    contador = 0
    while True:
        num = int(input('Digite um número (ou -1 para parar): '))
        if num == -1:
            break
        contador += 1
            
    print(f'\nForam digitados: {contador} números')

contar_numeros_flag()