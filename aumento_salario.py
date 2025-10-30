def salary_increase_calculation():
  print('Sistema de calculo de aumnento do salário')
  user_salary = float(input('Digite o salário atual: R$ '))
  
  if user_salary <= 280:
    user_percentage = 20
  elif user_salary <= 700:
    user_percentage = 15
  elif user_salary <= 1500:
    user_percentage = 10
  else:
    user_percentage = 5
    
  increase_value = user_salary * (user_percentage / 100)
  new_salary = user_salary + increase_value
  
  print(f'''
Salário antes do reajuste: R$ {user_salary:.2f}
Percentual de aumento {user_percentage}%
Valor do aumento: {increase_value:.2f}
Novo salário: {new_salary}
''')
  
salary_increase_calculation()