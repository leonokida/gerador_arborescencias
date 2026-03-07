# Programa que carrega uma topologia e exibe rotas entre dois nodos geradas com arborescências
# Autor: Leon Okida
# Última  modificação: 07/03/2026

import streamlit as st
import networkx as nx
import streamlit.components.v1 as components
from pyvis.network import Network

from gerador_arborescencias.gerador_aborescencias import gera_arborescencias

def main():
    st.set_page_config(page_title="Gerador de Arborescências", layout="wide")
    
    st.title("Visualização de Roteamento com Arborescências")
    st.sidebar.header("Configuração")

    # Carrega arquivo
    arquivo_upload = st.sidebar.file_uploader("Carregar arquivo da topologia", type=['txt'])
    if arquivo_upload is not None:
        try:
            linhas = arquivo_upload.getvalue().decode("utf-8").splitlines()
            grafo = nx.parse_edgelist(linhas)
            nx.set_edge_attributes(grafo, 1, "capacity")
            roteadores = sorted(list(grafo.nodes()))
        except Exception as e:
            st.error(f"Erro ao ler o arquivo: {e}")
            return

        # Seleciona origem e destino da rota
        st.sidebar.subheader("Selecionar origem e destino da rota")
        origem = st.sidebar.selectbox("Origem:", roteadores, index=0)
        destino = st.sidebar.selectbox("Destino:", roteadores, index=min(1, len(roteadores)-1))

        # Computa rotas com arborescências
        if st.sidebar.button("Computar Rotas"):
            with st.spinner("Computando rotas com arborescências..."):
                arborescencias = gera_arborescencias(grafo, destino)

            try:
                cores_nomes = [
                    'blue', 'red', 'gold', 'green', 
                    'purple', 'maroon', 'turquoise', 'orange'
                ]
                
                cores_pt = {
                    'blue': 'Azul', 'red': 'Vermelho', 'gold': 'Amarelo', 
                    'green': 'Verde', 'purple': 'Roxo', 'maroon': 'Bordô', 
                    'turquoise': 'Turquesa', 'orange': 'Laranja'
                }

                numero_arborescencias = nx.edge_connectivity(grafo)

                st.markdown(f"""
                    <div style="display: flex; align-items: center; gap: 20px; margin-bottom: 20px;">
                        <h3 style="margin: 0;">Resultados da Rota:</h3>
                        <div style="display: flex; align-items: center; gap: 8px;">
                            <span style="height: 15px; width: 15px; background-color: darkblue; border-radius: 50%; display: inline-block;"></span>
                            <span style="font-weight: bold;">Origem: {origem}</span>
                        </div>
                        <span style="font-size: 20px;">➝</span>
                        <div style="display: flex; align-items: center; gap: 8px;">
                            <span style="height: 15px; width: 15px; background-color: orange; border-radius: 50%; display: inline-block;"></span>
                            <span style="font-weight: bold;">Destino: {destino}</span>
                        </div>
                    </div>
                """, unsafe_allow_html=True)
                
                todas_as_rotas = []
                cols = st.columns(numero_arborescencias)
                
                for i in range(numero_arborescencias):
                    rota = nx.shortest_path(G=arborescencias[destino][i], source=origem, target=destino)
                    todas_as_rotas.append(rota)
                    
                    cor_atual = cores_nomes[i % len(cores_nomes)]
                    
                    with cols[i]:
                        st.markdown(f"**Rota #{i + 1}**")
                        st.markdown(f"<span style='color:{cor_atual}; font-weight:bold;'>{cores_pt[cor_atual]}</span>", unsafe_allow_html=True)
                        st.caption(" ➝ ".join(rota))

                st.markdown("---")
                # Passa as rotas e a lista de nomes de cores para a função de desenho
                exibir_grafo(grafo, todas_as_rotas, origem, destino, cores_nomes)

            except Exception as e:
                st.error(f"Erro ao calcular rotas: {e}")
    else:
        st.info("Aguardando upload do arquivo de topologia para iniciar.")
    
    with st.expander("Sobre"):
        st.markdown("""
## Sobre a ferramenta
* Esta é uma ferramenta interativa para o cálculo e visualização de rotas em grafos utilizando **arborescências**.  
* O código-fonte e a documentação da ferramenta estão disponíveis [aqui](https://github.com/leonokida/gerador_arborescencias).
## Autores
* Leon Okida | [laogoncalves@inf.ufpr.br](mailto:laogoncalves@inf.ufpr.br)
* André Vignatti | [vignatti@inf.ufpr.br](mailto:vignatti@inf.ufpr.br)
* Elias P. Duarte Jr. | [elias@inf.ufpr.br](mailto:elias@inf.ufpr.br)
        """)

def exibir_grafo(G, rotas, origem, destino, cores):
    """Renderiza o grafo não-direcionado com cores nomeadas nas rotas"""
    net = Network(height="600px", width="100%", bgcolor="#ffffff", font_color="black", directed=False)
    
    for node in G.nodes():
        cor_no = "lightblue"
        tamanho = 20
        if node == origem: cor_no = "darkblue"; tamanho = 25
        if node == destino: cor_no = "orange"; tamanho = 25
        net.add_node(node, label=str(node), color=cor_no, size=tamanho)

    # Mapeamento de arestas (frozenset para ignorar direção)
    arestas_coloridas = {}
    for idx, rota in enumerate(rotas):
        cor_rota = cores[idx % len(cores)]
        for u, v in zip(rota, rota[1:]):
            chave_aresta = frozenset([u, v])
            arestas_coloridas[chave_aresta] = cor_rota

    for u, v in G.edges():
        chave_atual = frozenset([u, v])
        
        if chave_atual in arestas_coloridas:
            cor_aresta = arestas_coloridas[chave_atual]
            largura = 7
        else:
            cor_aresta = "lightgray"
            largura = 1

        net.add_edge(u, v, color=cor_aresta, width=largura)

    net.save_graph("grafo_temp.html")
    with open("grafo_temp.html", 'r', encoding='utf-8') as f:
        components.html(f.read(), height=650)

if __name__ == "__main__":
    main()