"""Controles e renderização do gráfico unificado da visão geral."""

import streamlit as st

from graficos import grafico_visao_geral


def renderizar(dados, cor, cores):
    """Permite escolher indicador, agrupamento, formato e filtros do gráfico."""
    st.title("Visão geral da trajetória acadêmica")
    st.caption(
        "Explore diferentes momentos da trajetória acadêmica e compare os dados "
        "por sexo ou cor/raça."
    )

    indicador = st.selectbox(
        "Indicador",
        [
            "Estudantes ativos",
            "Ingressantes",
            "Formados",
            "Saídas registradas",
        ],
        key="visao-geral-indicador",
    )
    descricoes = {
        "Estudantes ativos": (
            "Contagem de estudantes únicos considerados ativos em cada ano."
        ),
        "Ingressantes": (
            "Contagem de estudantes únicos pelo ano letivo de início ou de matrícula."
        ),
        "Formados": (
            "Contagem de estudantes únicos pelo ano registrado de conclusão."
        ),
        "Saídas registradas": (
            "Conta a situação mais recente de abandono ou cancelamento pelo ano da "
            "última aula; quando essa data falta, usa a data do evento de matrícula."
        ),
    }
    st.caption(descricoes[indicador])

    sexos_disponiveis = dados["sexos"]
    cores_pele_disponiveis = dados["cores_pele"]
    separar_por = st.radio(
        "Dividir gráfico por",
        ["Total", "Sexo", "Cor/raça"],
        index=0,
        horizontal=True,
        key="visao-geral-dividir-por-v2",
    )
    tipo = st.selectbox(
        "Tipo de gráfico",
        ["Linha", "Colunas agrupadas", "Colunas empilhadas"],
        key="visao-geral-tipo-grafico",
    )
    controles_filtros = st.columns(2)
    sexos = controles_filtros[0].pills(
        "Filtrar sexo",
        sexos_disponiveis,
        default=sexos_disponiveis,
        selection_mode="multi",
        key="visao-geral-filtro-sexo",
    )
    cores_pele = controles_filtros[1].pills(
        "Filtrar cor/raça",
        cores_pele_disponiveis,
        default=cores_pele_disponiveis,
        selection_mode="multi",
        key="visao-geral-filtro-cor-pele",
    )

    dados_indicador = dados["series_anuais"].loc[
        dados["series_anuais"]["Indicador"] == indicador
    ]
    if not dados["anos"] or dados_indicador.empty:
        st.info(
            f"Não há registros com ano válido para o indicador “{indicador}”."
        )
        return
    if not cores_pele_disponiveis:
        st.warning("A fonte não trouxe categorias de cor/raça para dividir o gráfico.")
    if not sexos or not cores_pele:
        st.info("Selecione pelo menos uma opção em cada filtro para exibir o gráfico.")
        return
    dados_filtrados = dados_indicador.loc[
        dados_indicador["Sexo"].isin(sexos)
        & dados_indicador["Cor_Pele"].isin(cores_pele)
    ]
    if dados_filtrados.empty:
        st.info("Não há dados para o indicador e os filtros selecionados.")
        return
    if tipo == "Colunas empilhadas":
        st.caption("As colunas empilhadas mostram contagens, não percentuais.")

    st.altair_chart(
        grafico_visao_geral(
            dados, cor, cores, separar_por, sexos, cores_pele, tipo, indicador
        ),
        use_container_width=True,
    )
