print('1- Somar')
print('2- Subtrair')
print('0- Sair')
resposta = int(input('Digite a opção desejada: '))
while resposta != 0:
    if resposta == 1:
        n1 = float(input('Digite o primeiro número: '))
        n2 = float(input('Digite o segundo número: '))
        resultado = n1 + n2
        print(f'O resultado da soma é: {resultado:.2f}')
    elif resposta == 2:
        n1 = float(input('Digite o primeiro número: '))
        n2 = float(input('Digite o segundo número: '))
        resultado = n1 - n2
        print(f'O resultado da subtração é: {resultado:.2f}')
    else:
        print('Opção inválida. Tente novamente.')