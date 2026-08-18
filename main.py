# -*- coding: utf-8 -*-
"""
As Organizações Tabajara resolveram dar um aumento de salário aos seus colaboradores e lhe 
contraram para desenvolver o programa que calculará os reajustes.
1. Faça um programa que recebe o salário de um colaborador e o reajuste segundo o 
seguinte critério, baseado no salário atual:
2. salários até R$ 280,00 (incluindo) : aumento de 20%
3. salários entre R$ 280,00 e R$ 700,00 : aumento de 15%
4. salários entre R$ 700,00 e R$ 1500,00 : aumento de 10%
5. salários de R$ 1500,00 em diante : aumento de 5% Após o aumento ser realizado, 
informe na tela:
6. o salário antes do reajuste;
7. o percentual de aumento aplicado;
8. o valor do aumento;
9. o novo salário, após o aumento.

"""

salarioatual = float(input ('digite o salário atual: '))
if salarioatual <= 280.00:
    valor1 = salarioatual * 0.2 
    print('\n O salário antes do reajuste é:',(salarioatual))
    print('\n O percentual de aumento aplicado: 20%')
    print ('\n O percentual foi:',(valor1))
    print(f'\n O novo salário: {(salarioatual)+(valor1)}')
if salarioatual > 280 and salarioatual <= 700:
   valor2 = salarioatual * 0.15 
   print('\n O salário antes do reajuste é:',(salarioatual))
   print('\n O percentual de aumento aplicado: 15%')
   print ('\n O percentual foi:',(valor2))
   print(f'\n O novo salário: {(salarioatual)+(valor2)}')

if salarioatual > 700 and salarioatual <= 1500:
   valor3 = salarioatual * 0.10 
   print('\n O salário antes do reajuste é:',(salarioatual))
   print('\n O percentual de aumento aplicado: 10%')
   print ('\n O percentual foi:',(valor3))
   print(f'\n O novo salário: {(salarioatual)+(valor3)}') 
else:
   salarioatual > 1500
   valor4 = salarioatual * 0.05 
   print('\n O salário antes do reajuste é:',(salarioatual))
   print('\n O percentual de aumento aplicado: 5%')
   print ('\n O percentual foi:',(valor4))
   print(f'\n O novo salário: {(salarioatual)+(valor4)}')
   