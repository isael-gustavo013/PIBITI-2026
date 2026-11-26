"""Resumo de matrículas por situação, com tabelas e gráfico por sexo."""

import altair as alt
import streamlit as st


def _numero(valor):
    """Formata contagens inteiras com separador de milhar usado no painel."""
    return f"{valor:,}".replace(",", ".")


def _cartao(titulo, total, feminino, masculino):
    """Monta a tabela compacta de totais usada em cada indicador da página."""
    return (
        '<section class="test-summary-table-wrap">'
        f'<h3>{titulo}</h3><table class="test-summary-table"><thead><tr>'
        '<th>Total</th><th>Mulheres</th><th>Homens</th></tr></thead><tbody><tr>'
        f'<td>{_numero(total)}</td><td>{_numero(feminino)}</td><td>{_numero(masculino)}</td>'
        '</tr></tbody></table></section>'
    )


def _grafico_situacoes(df):
    """Compara o número de matrículas em cada situação e sexo."""
    ordem = ["Cancelado", "Abandono", "Trancado", "Matriculado", "Concludente", "Formado", "Outros"]
    return (
        alt.Chart(df)
        .mark_bar(size=17)
        .encode(
            y=alt.Y("Situação:N", title="Situação de matrícula", sort=ordem),
            yOffset=alt.YOffset("Sexo:N", sort=["Feminino", "Masculino"]),
            x=alt.X("Matrículas:Q", title="Número de matrículas", scale=alt.Scale(domainMin=0)),
            color=alt.Color("Sexo:N", title=None,
                scale=alt.Scale(domain=["Feminino", "Masculino"], range=["#1976A5", "#185F28"])),
            tooltip=[
                alt.Tooltip("Situação:N", title="Situação"),
                alt.Tooltip("Sexo:N", title="Sexo"),
                alt.Tooltip("Matrículas:Q", title="Matrículas", format=".0f"),
            ],
        )
        .properties(height=363)
        .configure(font="Segoe UI")
        .configure_axis(labelFont="Segoe UI", titleFont="Segoe UI",
            labelColor="#585C5D", titleColor="#000000")
        .configure_legend(labelFont="Segoe UI", titleFont="Segoe UI",
            labelColor="#000000", titleColor="#000000")
    )


def renderizar(dados):
    """Exibe totais agregados e a distribuição de registros por situação."""
    situacoes = dados["situacoes_matricula"]

    def somar(categorias=None):
        registros = situacoes if categorias is None else situacoes[
            situacoes["Situação"].isin(categorias)
        ]
        por_sexo = registros.groupby("Sexo")["Matrículas"].sum()
        return (
            int(registros["Matrículas"].sum()),
            int(por_sexo.get("Feminino", 0)),
            int(por_sexo.get("Masculino", 0)),
        )

    st.title("Situação de Matrícula")
    col_cards, col_chart = st.columns([1.2, 1], gap="small")

    with col_cards:
        tabelas = [
            ("Total de matrículas", somar()),
            ("Matrículas ativas", somar(["Matriculado"])),
            ("Matrículas sem êxito", somar(["Abandono", "Cancelado"])),
            ("Matrículas com êxito", somar(["Formado"])),
        ]
        for titulo, (quantidade, mulheres, homens) in tabelas:
            st.markdown(
                _cartao(titulo, quantidade, mulheres, homens),
                unsafe_allow_html=True,
            )
        st.caption(
            "Os valores contam registros de matrícula; concludentes aparecem como uma situação própria no gráfico."
        )

    with col_chart:
        with st.container(key="test-chart-panel"):
            st.markdown('<div class="test-chart-title">Número de Matrículas por Situação</div>',
                unsafe_allow_html=True)
            st.altair_chart(_grafico_situacoes(dados["situacoes_matricula"]), use_container_width=True)
