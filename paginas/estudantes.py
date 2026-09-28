import streamlit as st

from graficos import grafico_resumo_alunos, grafico_sexo


def renderizar(dados, cores, tipo):
    if tipo == "barras":
        barras_sexo, barras_resumo = st.tabs(("Filtrado por Sexo", "Resumo do TESTE"))
        with barras_sexo:
            _renderizar_grafico_sexo(dados, cores, "barras")
        with barras_resumo:
            st.markdown("### Indicadores gerais de alunos")
            total_alunos = dados["resumo_alunos"]["total"]
            st.metric("Total de alunos", f"{total_alunos:,}".replace(",", "."))
            st.caption(
                "Os valores seguem os mesmos critérios e totais apresentados na seção TESTE."
            )
            st.altair_chart(
                grafico_resumo_alunos(dados, cores), use_container_width=True
            )
        return

    _renderizar_grafico_sexo(dados, cores, tipo)


def _renderizar_grafico_sexo(dados, cores, tipo):
    titulo = "linha" if tipo == "linha" else "barras"
    st.markdown(f"### Estudantes ativos por ano — gráfico de {titulo}")
    st.caption(
        "O ano da conclusão não é contado como ano ativo. Para abandono e cancelamento, o último ano só entra "
        "na contagem quando o aluno esteve ativo por mais de 60% do ano; os demais casos vão até o último ano dos dados."
    )
    with st.container(border=True):
        st.altair_chart(grafico_sexo(dados, cores, tipo), use_container_width=True)
