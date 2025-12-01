# Retorna a indice de  alunos com nota maior ou igual a 6
def indices_aprovados(lista):
    indices = []

    for i in range(len(lista)):
        if lista[i] >= 6:
            indices.append(i)

    return indices

# função principal
def main():
    
    # entrada de dados:
    notas = []
    print("Digite as notas dos 50 alunos:")
    for i in range(50):
        n = float(input(f"Digite a nota do aluno {i + 1}: "))
        notas.append(n)

    # processamento
    resultado = indices_aprovados(notas)

    # saída de dados
    print(f"Índices dos aprovados: {resultado}")

# função principal
if __name__ == "__main__":
    main()