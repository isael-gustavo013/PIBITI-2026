import streamlit as st

from graficos import grafico_visao_geral


def renderizar(dados, cor, cores):
    st.markdown("### Estudantes ativos por ano")
    st.caption(
        "Ajuste os filtros para comparar o total, o sexo ou a cor/raça. "
        "As contagens representam estudantes únicos considerados ativos em cada ano."
    )

    sexos_disponiveis = dados["sexos"]
    cores_pele_disponiveis = dados["cores_pele"]
    separar_por = st.radio(
        "Dividir gráfico por",
        ["Total", "Sexo", "Cor/raça"],
        index=2,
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

    if not dados["anos"] or dados["por_grupo"].empty:
        st.info("Não há dados anuais para exibir com os filtros atuais.")
        return
    if not cores_pele_disponiveis:
        st.warning("A fonte não trouxe categorias de cor/raça para dividir o gráfico.")
    if not sexos or not cores_pele:
        st.info("Selecione pelo menos uma opção em cada filtro para exibir o gráfico.")
        return
    if tipo == "Colunas empilhadas":
        st.caption("As colunas empilhadas mostram contagens, não percentuais.")

    st.altair_chart(
        grafico_visao_geral(
            dados, cor, cores, separar_por, sexos, cores_pele, tipo
        ),
        use_container_width=True,
    )
