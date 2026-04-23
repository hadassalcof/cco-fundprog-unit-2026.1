somador_pares = 0
for numero in range(1, 9):
    numero = int(input('Digite um número: '))
    if numero % 2 == 0:
        somador_pares += numero
print(f'A soma dos números pares é: {somador_pares}')