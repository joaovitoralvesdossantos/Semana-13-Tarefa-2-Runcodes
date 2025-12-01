# função Soma cumulativa
def soma_cumulativa(lista):
    nova_lista = []
    soma = 0

    # loop para fazer a soma
    for valor in lista:
        soma += valor
        nova_lista.append(soma)

    return nova_lista

# função principal
def main():
 
    # entrada de dados
    lista = []
    print("Digite os números para a soma cumulativa (0 para encerrar):")
    while True:
        n = int(input("Digite um número: "))
        if n == 0:
            break
        lista.append(n)

    # processamento
    resultado = soma_cumulativa(lista)

    # saída de dados
    print(f"Soma cumulativa: {resultado}")

# chama a função principal:
if __name__ == "__main__":
    main()