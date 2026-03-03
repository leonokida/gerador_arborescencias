# Exemplo 1: gera arborescências no grafo que representa a topologia da RNP

import networkx as nx
from gerador_arborescencias.main import gera_arborescencias

# Carrega grafo do arquivo
grafo_rnp = nx.read_edgelist("./topologias/rnp.txt")

# Gera arborescências
arborescencias_rnp = gera_arborescencias(grafo_rnp)

# Exemplo de roteamento usando arborescências: curitiba -> salvador
origem = "curitiba"
destino = "salvador"

# Programa falha em campo_grande
falhas = set()
falhas.add("campo_grande")

# Indica arborescência sendo utilizada para gerar rota
indice_arborescencia = 0

# Roteador que está com o pacote
local = origem

# Indica caminho percorrido
caminho = []

while True:
    if local == destino:
        print(f"O pacote chegou ao destino: {local}")
        caminho.append(local)
        print(f"Caminho percorrido: {caminho}")
        break

    print(f"O pacote está em: {local}")
    caminho.append(local)

    # Utiliza-se o método successors() de nx.DiGraph para obter o próximo hop
    # successors() retorna iterator, por isso deve-se usar for para acessá-lo
    proximo_hop = None
    for sucessor in arborescencias_rnp[destino][indice_arborescencia].successors(local):
        proximo_hop = sucessor
        break

    print(f"O pacote será enviado para: {proximo_hop}")

    if proximo_hop in falhas:
        print(f"Foi detectada falha em {proximo_hop}! Muda de arborescência e tenta novamente")
        indice_arborescencia += 1
    else:
        local = proximo_hop
