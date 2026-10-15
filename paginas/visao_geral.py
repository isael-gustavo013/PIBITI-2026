import streamlit as st

from graficos import grafico_totais
from paginas import estudantes


def renderizar(dados, cor, cores):
    # Cada conteúdo antes separado em Gráfico de barras fica como aba própria.
    situacao, evolucao, barras_sexo, barras_pele, resumo_alunos = st.tabs(
        (
            "Visão Geral",
            "Filtrado por Sexo",
            "Barras por Sexo",
            "Barras por Cor de Pele",
            "Resumo de Alunos",
        )
    )

    with situacao:
        _renderizar_situacao(dados, cor)

    with evolucao:
        estudantes.renderizar(dados, cores, "linha")

    with barras_sexo:
        estudantes.renderizar(dados, cores, "barras")

    with barras_pele:
        estudantes.renderizar_grafico_cor_pele(dados)

    with resumo_alunos:
        estudantes.renderizar_resumo_alunos(dados, cores)


def _renderizar_situacao(dados, cor):
    totais = dados["totais"]["Estudantes ativos"]
    anos = dados["totais"]["Ano"]
    indice_pico = totais.idxmax()
    st.markdown('<div class="section-label">Resumo do período</div>', unsafe_allow_html=True)
    cartoes = st.columns(3)
    media_formatada = f"{totais.mean():,.1f}".replace(",", "X").replace(".", ",").replace("X", ".")
    cartoes[0].markdown(
        '<div class="summary-card"><div class="label">Média anual de estudantes ativos</div>'
        f'<div class="value">{media_formatada}</div></div>',
        unsafe_allow_html=True,
    )
    cartoes[1].markdown(
        '<div class="summary-card info"><div class="label">Maior número em um ano</div>'
        f'<div class="value">{int(anos.loc[indice_pico])} · {int(totais.loc[indice_pico])}</div></div>',
        unsafe_allow_html=True,
    )
    cartoes[2].markdown(
        f'<div class="summary-card"><div class="label">Ativos em {int(anos.iloc[-1])}</div>'
        f'<div class="value">{int(totais.iloc[-1])}</div></div>',
        unsafe_allow_html=True,
    )
    st.markdown("### Estudantes ativos por ano")
    st.caption("Visão agregada de todos os anos disponíveis na planilha.")
    st.altair_chart(grafico_totais(dados, cor), use_container_width=True)
