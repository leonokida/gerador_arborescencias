# Gerador de Arborescências
## Autores: Leon Okida, Elias P. Duarte Jr. e André Vignatti

Este repositório provê uma ferramenta interativa para o cálculo e visualização de rotas em grafos utilizando **arborescências disjuntas em arestas**. Ela pode ser acessada em [roteamentocomarborescencias.streamlit.app](https://roteamentocomarborescencias.streamlit.app/).

## Sobre a Ferramenta
* A ferramenta consiste em um programa que recebe um grafo, representando uma topologia, e dois vértices que representam a origem e o destino de um pacote.
* A partir da conectividade de aresta $\lambda$ do grafo, o programa decompõe a topologia em $\lambda$ arborescências enraizadas no vértice de destino.
* Essas arborescências são utilizadas para computar $\lambda$ rotas distintas entre a origem e o destino.
* Por fim, a ferramenta exibe graficamente as rotas sobre a topologia.

## Arquitetura da Ferramenta
A ferramenta é dividida em dois componentes principais:

1.  **Gerador de arborescências (`gerador_arborescencias/`):** Contém a lógica que recebe um `nx.Graph` e retorna as arborescências calculadas para o destino selecionado.
2.  **Interface Visual (`main.py`):** Gerencia o upload de arquivos, a seleção de origem e destino via barra lateral e a visualização do grafo com as rotas usando a biblioteca `Pyvis`.

## Instalação
A ferramenta requer Python 3.10+. Para configurar o ambiente, instale as dependências necessárias:

```bash
# Clone o repositório
$ git clone https://github.com/leonokida/gerador_arborescencias.git
$ cd gerador_arborescencias

# Instale as dependências
$ pip install -r requirements.txt
```

As dependências principais são as bibliotecas `networkx`, `streamlit` e `pyvis`.

## Execução
### Acessando a ferramenta
A ferramenta está disponível no site [roteamentocomarborescencias.streamlit.app](https://roteamentocomarborescencias.streamlit.app/).  
Alternativamente, para executar a ferramenta localmente, instale-a e execute o comando:
```bash
$ streamlit run main.py
```
A ferramenta estará disponível em `http://localhost:8501/`.
### Fluxo de uso
1. Na aba lateral, carregue o arquivo com a topologia da rede, no formato de lista de arestas.
2. Selecione a **origem** e o **destino**.
3. Clique em **"Computar Rotas"**.
4. A ferramenta exibirá as rotas computadas e a visualização gráfica delas sobre a topologia completa.

## Formato do arquivo de entrada
O arquivo deve ser um texto simples no formato de [lista de arestas](https://networkx.org/documentation/stable/reference/readwrite/edgelist.html), onde cada linha representa uma aresta da topologia:
```txt
s a
s f

f g

a b
a c
a e

c d

b t
e t
d t
g t
```