def hanoi(n, origem, destino, auxiliar):
    """
    Resolve o problema das Torres de Hanói de forma recursiva.
    Imprime a sequência de passos para mover n discos.
    """
    # Caso Base: Apenas 1 disco para mover
    if n == 1:
        print(f"Mover disco 1 de {origem} para {destino}")
        return
    
    # Passo Recursivo 1: Mover n-1 discos da Origem para o Auxiliar (usando o Destino como apoio)
    hanoi(n - 1, origem, auxiliar, destino)
    
    # Passo 2 (Central): Mover o maior disco (n) diretamente da Origem para o Destino
    print(f"Mover disco {n} de {origem} para {destino}")
    
    # Passo Recursivo 3: Mover os n-1 discos do Auxiliar para o Destino (usando a Origem como apoio)
    hanoi(n - 1, auxiliar, destino, origem)

# Exemplo de uso com N = 3 discos
if __name__ == "__main__":
    print("Resolução para 3 discos:")
    hanoi(3, 'A', 'C', 'B')