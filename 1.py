# Multiplica uma lista por uma constante
def multiplica_constante(lista, constante):
    nova_lista = []

    for valor in lista:
        novo_valor = valor * constante
        nova_lista.append(novo_valor)

    return nova_lista

# função principal
def main():

    # leitura da lista até digitar 0
    lista = []
    print("Digite os números da lista (0 para encerrar):")
    while True:
        n = int(input("Digite um número: "))
        if n == 0:
            break
        lista.append(n)

    # entrada de dados
    constante = int(input("Digite a constante de multiplicação: "))

    # processamento
    resultado = multiplica_constante(lista, constante)

    # saída de dados
    print(f"Resultado: {resultado}")

# chama a função principal
if __name__ == "__main__":
    main()