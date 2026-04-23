salario = float(input("Digite o salário do funcionário: "))
if salario < 1501:
    aumento = salario * 0.15
    reajuste = salario + aumento
    print(f'O salário reajustado é de R${reajuste:.2f}')
elif salario >= 1500 and salario <= 3000:
    aumento = salario * 0.1
    reajuste = salario + aumento
    print(f'O salário reajustado é de R${reajuste:.2f}')
else:
    aumento = salario * 0.05
    reajuste = salario + aumento
    print(f'O salário reajustado é de R${reajuste:.2f}')