def somar_numeros_flag():
    print('Soma de Números (Pare com -999)')
    
    soma = 0
    while True:
        num = int(input('Digite um número (ou -999 para parar): '))
        if num == -999:
            break
        soma += num
            
    print(f'\nA soma total é: {soma}')

somar_numeros_flag()