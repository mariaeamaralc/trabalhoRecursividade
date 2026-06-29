def busca_binaria(array, valor, inicio, fim):
    """
    Implementa a Busca Binária de forma recursiva em uma lista ordenada.
    Retorna o índice do valor se encontrado, ou -1 caso contrário.
    """
    # Caso Base de Falha: o intervalo de busca tornou-se inválido
    if inicio > fim:
        return -1
    
    # Calcula o ponto médio do intervalo atual
    meio = (inicio + fim) // 2
    
    # Caso Base de Sucesso: o valor foi encontrado no ponto médio
    if array[meio] == valor:
        return meio
    
    # Passo Recursivo 1: o valor procurado é menor, busca na metade esquerda
    elif valor < array[meio]:
        return busca_binaria(array, valor, inicio, meio - 1)
    
    # Passo Recursivo 2: o valor procurado é maior, busca na metade direita
    else:
        return busca_binaria(array, valor, meio + 1, fim)

# Exemplo de uso
if __name__ == "__main__":
    lista_ordenada = [10, 23, 45, 70, 11, 15, 20] # Exemplo conceitual
    # Nota: A lista precisa estar de fato ordenada:
    lista_correta = [10, 15, 20, 23, 45, 70, 90]
    alvo = 23
    
    resultado = busca_binaria(lista_correta, alvo, 0, len(lista_correta) - 1)
    
    if resultado != -1:
        print(f"Valor {alvo} encontrado no índice {resultado}.")
    else:
        print(f"Valor {alvo} não encontrado na lista.")