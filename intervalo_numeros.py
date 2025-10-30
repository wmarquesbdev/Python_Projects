def gerar_intervalo_numeros():
    print('Gerador de Intervalo')
    
    num1 = int(input('Digite o primeiro número inteiro: '))
    num2 = int(input('Digite o segundo número inteiro: '))
    
    if num1 < num2:
        inicio = num1
        fim = num2
    else:
        inicio = num2
        fim = num1
        
    print(f'\nNúmeros entre {inicio} e {fim}:')
    for i in range(inicio + 1, fim):
        print(i)

gerar_intervalo_numeros()