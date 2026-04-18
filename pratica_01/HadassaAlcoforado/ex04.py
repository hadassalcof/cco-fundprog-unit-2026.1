idade = int(input("Digite sua idade: "))
experiencia = int(input('Digite quantos anos de experiência: '))

acesso = (idade >= 18) and (experiencia >= 2)

print(f'Acesso permitido: {acesso}')
