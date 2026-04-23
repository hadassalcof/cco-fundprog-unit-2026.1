alunos = int(input("Digite o número de alunos: "))
aprovados = 0
recuperacao = 0
reprovados = 0

for i in range(alunos):
    nota = float(input(f"Digite a nota do aluno {i + 1}: "))
    if nota >= 7:
        aprovados += 1
    elif nota >= 5:
        recuperacao += 1
    else:
        reprovados += 1

print(f"Quantidade de alunos aprovados: {aprovados}")
print(f"Quantidade de alunos em recuperação: {recuperacao}")
print(f"Quantidade de alunos reprovados: {reprovados}")