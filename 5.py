# Faz a coversão da string para numero
def converter(valor):
    try:
        return float(valor)
    except ValueError:
        return valor
    
# Verifica se uma lista está ordenada
def esta_ordenado(lista):
    for i in range(len(lista) - 1):
        if lista[i] > lista[i + 1]:
            return False
    return True

# função principal
def main():

    # entrada de dados
    n = int(input("Digite a quantidade de elementos da lista: "))  
    lista = []
    print(f"Digite os {n} valores:")
    for i in range(n):
        numero = input(f"Digite o {i + 1}º valor: ").strip()
        valor = converter(numero) 
        lista.append(valor)

    # processamento
    resultado = esta_ordenado(lista)

    # saída de dados:
    if resultado:
        print("LISTA ORDENADA")
    else:
        print("LISTA NÃO ORDENADA")

# chama a função principal
if __name__ == '__main__':
    main()