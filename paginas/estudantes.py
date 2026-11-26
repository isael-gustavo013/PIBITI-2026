"""Componentes de gráficos e indicadores sobre a trajetória estudantil."""

import streamlit as st

from graficos import grafico_cor_pele, grafico_resumo_alunos, grafico_sexo


def renderizar(dados, cores, tipo):
    """Exibe o gráfico anual de estudantes ativos agrupado por sexo."""
    _renderizar_grafico_sexo(dados, cores, tipo)


def renderizar_grafico_cor_pele(dados):
    """Exibe as séries anuais quando há categorias de cor/raça disponíveis."""
    st.markdown("### Estudantes ativos por ano — filtrado por cor de pele")
    if not dados["cores_pele"]:
        st.info("A planilha não contém valores de cor de pele para exibir.")
        return

    st.caption(
        "A classificação usa o campo de cor/raça disponível na planilha. "
        "‘Não dispõe da informação’, ‘Não quis declarar cor/raça’ e registros vazios "
        "são agrupados como ‘Não Informado’."
    )
    with st.container(border=True):
        st.altair_chart(grafico_cor_pele(dados), use_container_width=True)


def renderizar_resumo_alunos(dados, cores):
    """Mostra o total de pessoas e os indicadores agregados por grupo."""
    st.markdown("### Indicadores gerais de alunos")
    total_alunos = dados["resumo_alunos"]["total"]
    st.metric("Total de alunos", f"{total_alunos:,}".replace(",", "."))
    st.caption(
        "Os valores seguem os mesmos critérios e totais apresentados na seção TESTE."
    )
    st.altair_chart(grafico_resumo_alunos(dados, cores), use_container_width=True)


def _renderizar_grafico_sexo(dados, cores, tipo):
    """Apresenta e explica a série anual por sexo no formato escolhido."""
    titulo = "linha" if tipo == "linha" else "barras"
    st.markdown(f"### Estudantes ativos por ano — gráfico de {titulo}")
    st.caption(
        "O ano da conclusão não é contado como ano ativo. Para abandono e cancelamento, o último ano só entra "
        "na contagem quando o aluno esteve ativo por mais de 60% do ano; os demais casos vão até o último ano dos dados."
    )
    with st.container(border=True):
        st.altair_chart(grafico_sexo(dados, cores, tipo), use_container_width=True)
