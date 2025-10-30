def calcular_soma_ou_multiplicacao():
    print('Calculadora A e B')
    
    a = int(input('Digite o valor de A (inteiro): '))
    b = int(input('Digite o valor de B (inteiro): '))
    
    if a == b:
        c = a + b
    else:
        c = a * b
        
    print(f'\nO resultado (C) é: {c}')

calcular_soma_ou_multiplicacao()