# Gerador de Arborescências
## Autores: Leon Okida, Elias P. Duarte Jr. e André Vignatti

## Sobre a Ferramenta
A ferramenta consiste em um programa que, dado um grafo com conectividade de aresta igual a `c`, o decompõe em `c` arborescências disjuntas em arestas enraizadas em um mesmo vértice.  
No contexto de roteamento tolerante a falhas, as arborescências enraizadas em um vértice `r` definem caminhos disjuntos de outros vértices para `r`.

## Arquitetura da Ferramenta
A ferramenta possui o arquivo `gerador_arborescencias/main.py`, que possui a função `gera_arborescencias`. Essa função recebe um objeto do tipo `nx.Graph`, representando um grafo com conectividade de aresta igual a `c`, e retorna um dicionário do tipo `dict` contendo `c` arborescências para cada um dos vértices do grafo.  

## Instalação
A ferramenta utiliza a linguagem de programação Python 3, sendo a versão `3.10` utilizada na máquina do autor.  
O projeto depende da biblioteca [`NetworkX`](https://networkx.org/en/), que pode ser instalada com o comando:  
```bash
$ pip install -r requirements.txt
```

## Execução de exemplo
O exemplo que mostra o roteamento tolerante a falhas com arborescências de um pacote com origem em Curitiba e destino em Salvador, com uma falha no roteador de Campo Grande, está no arquivo `exemplo_1.py`. Ele pode ser executado com o seguinte comando:
```bash
$ python3 exemplo_1.py
```