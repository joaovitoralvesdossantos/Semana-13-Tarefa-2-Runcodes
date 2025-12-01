# Multiplica elementos com índice par por 3 e ímpar 5
def processa_lista(lista):
    # ordena a lista
    lista.sort()

    nova_lista = []

    # cria nova lista com multiplicações
    for i in range(len(lista)):
        if i % 2 == 0:     
            nova_lista.append(lista[i] * 3)
        else:              
            nova_lista.append(lista[i] * 5)

    return nova_lista

# função principal
def main():
    # entrada de dados
    lista = []
    print("Digite 100 números inteiros:")
    for i in range(100):
        n = int(input(f"Digite o {i + 1}º número: "))
        lista.append(n)

    # processamento
    resultado = processa_lista(lista)

    # saída de dados
    print(f"Resultado processado: {resultado}")

# chama a função principal
if __name__ == "__main__":
    main()