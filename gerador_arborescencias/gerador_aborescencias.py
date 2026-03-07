# Programa que gera arborescências dada uma topologia
# Autor: Leon Okida
# Última  modificação: 07/03/2026

import networkx as nx
import copy

def _condicao_1(r: str | int, c: int, grafo: nx.DiGraph) -> bool:
    # Testa condição 1 de existência de arborescências utilizando avaliação de fluxo máximo
    aux = copy.deepcopy(grafo)
    super_fonte = "condicao_1_s"
    aux.add_node(super_fonte)

    for i in range(c):
        intermediario = f"condicao_1_i_{i}"
        aux.add_edge(super_fonte, intermediario, capacity=1)
        aux.add_edge(intermediario, r, capacity=1)

    for vertice in sorted(grafo.nodes()):
        if nx.algorithms.maximum_flow_value(aux, super_fonte, vertice, flow_func=nx.algorithms.flow.edmonds_karp) < c:
            return False
    
    return True

def _condicao_2(r: str | int, u: str | int, v: str | int, c: int, j: int, grafo: nx.DiGraph, arcos_usados: set) -> bool:
    # Testa condição 2 para adicionar arco à arborescência utilizando avaliação de fluxo máximo
    aux = copy.deepcopy(grafo)
    for arco in arcos_usados:
        aux.remove_edge(*arco)

    for i in range(j + 1, c):
        intermediario = f"condicao_2_i_{i}"
        aux.add_edge(u, intermediario, capacity=1)
        aux.add_edge(intermediario, r, capacity=1)

    return nx.algorithms.maximum_flow_value(aux, u, v, flow_func=nx.algorithms.flow.edmonds_karp) >= c - j + 1

def _computa_arborescencias_r(r: str | int, c: int, grafo: nx.Graph) -> list[nx.DiGraph]:
    # Usa o algoritmo de Tarjan para gerar c arborescências disjuntas em arestas e enraizadas em r
    
    # Transforma grafo em direcionado
    digrafo = grafo.to_directed()

    arcos_usados = set()
    arborescencias = list()

    # Verifica condição 1 de existência de arborescências
    if not _condicao_1(r, c, digrafo):
        raise Exception(f"Falhou a condição 1 para gerar {c} arborescências enraizadas em {r}")
    
    for j in range(1, c + 1):
        arbo = nx.DiGraph()
        arbo.add_node(r)
        # Gera conjunto inicial de arcos canidatos: os que saem de r e não foram usados
        arcos_candidatos = set(digrafo.out_edges(r)) - arcos_usados

        while len(arbo) < len(digrafo):
            # Itera sobre arcos candidatos
            arcos_candidatos_iteravel = sorted(arcos_candidatos)
            for u, v in arcos_candidatos_iteravel:
                # Remove de arcos_candidatos
                arcos_candidatos.remove((u, v))
                
                # Continua se não for candidato válido e*
                if v in arbo:
                    continue

                # Verifica condição 2
                # Se verdadeira, aumenta espaço de busca de arcos
                if _condicao_2(r, u, v, c, j, digrafo, arcos_usados):
                    arbo.add_edge(u, v)
                    arcos_usados.add((u, v))
                    arcos_candidatos.update(set(digrafo.out_edges(v)) - arcos_usados)
                    break

        if not nx.is_arborescence(arbo):
            raise Exception(f"Falhou em criar a #{j}-ésima arborescência enraizada em {r}")

        # Inverte a arborescência para criar caminhos para r
        arborescencias.append(arbo.reverse())
        print(f"Criou a #{j}-ésima arborescência enraizada em {r}")
    
    return arborescencias

def gera_arborescencias(grafo: nx.Graph, raiz: str | int = None) -> dict[str | int, list[nx.DiGraph]]:
    # Calcula o número de arborescências que podem ser geradas
    c = nx.edge_connectivity(grafo)
    print(f"A conectividade de aresta do grafo é: {c}")

    arborescencias = dict()

    # Se raiz é indefinida, gera arborescências para a topologia inteira;
    # Senão, gera apenas para a raiz desejada
    if raiz is not None:
        raizes = [raiz]
    else:
        raizes = grafo.nodes

    # Itera sobre raizes selecionadas para processamento
    for r in raizes:
        # Gera c arborescências enraizadas em r
        arborescencias_r = _computa_arborescencias_r(
            r=r, 
            c=c,
            grafo=grafo
        )
        arborescencias[r] = arborescencias_r

    return arborescencias
