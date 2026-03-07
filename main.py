# Programa que carrega uma topologia e exibe rotas entre dois nodos geradas com arborescências
# Autor: Leon Okida
# Última  modificação: 07/03/2026

import networkx as nx
import os
import sys

from gerador_arborescencias.gerador_aborescencias import gera_arborescencias

def main():
    # 1. Verifica se o caminho do arquivo foi passado via linha de comando
    if len(sys.argv) < 2:
        print("Erro: Você deve passar o caminho do arquivo de topologia.")
        print("Exemplo: python main.py ./topologias/rnp.txt")
        return

    caminho_arquivo = sys.argv[1]

    if not os.path.exists(caminho_arquivo):
        print(f"Erro: Arquivo '{caminho_arquivo}' não encontrado.")
        return

    # 2. Carrega o grafo do arquivo fornecido
    try:
        grafo = nx.read_edgelist(caminho_arquivo)
        nx.set_edge_attributes(grafo, 1, "capacity")
    except Exception as e:
        print(f"Erro ao ler o arquivo: {e}")
        return

    # 3. Exibe os nós disponíveis e recebe input do usuário
    roteadores = sorted(list(grafo.nodes()))
    print("--- Roteadores disponíveis na topologia ---")
    print("\n".join(roteadores))
    print("-" * 40)

    origem = input("\nDigite o roteador de ORIGEM: ").strip()
    destino = input("Digite o roteador de DESTINO: ").strip()

    # Validação básica dos inputs
    if origem not in grafo or destino not in grafo:
        print("Erro: Origem ou destino não existem na topologia.")
        return

    # 4. Gera arborescências
    print("\nComputando rotas com arborescências... aguarde.")
    arborescencias = gera_arborescencias(grafo, destino)

    # 5. Calcula e exibe as rotas
    try:
        numero_arborescencias = nx.edge_connectivity(grafo)
        
        print("\n" + "*"*60)
        print(f"* Rotas geradas de '{origem}' para '{destino}':")
        
        for i in range(numero_arborescencias):
            # Acessa a i-ésima arborescência enraizada no destino
            rota = nx.shortest_path(G=arborescencias[destino][i], source=origem, target=destino)
            print(f"* [Rota #{i}]: {' -> '.join(rota)}")
            
        print("*"*60)
    except Exception as e:
        print(f"Erro ao calcular rotas: {e}")

if __name__ == "__main__":
    main()