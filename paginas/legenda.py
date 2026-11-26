"""Explicações dos termos e das situações exibidas no painel."""

import streamlit as st


def renderizar():
    """Apresenta as definições das categorias usadas nos resultados."""
    explicacoes = [
        (
            "Matriculado",
            "Registro com vínculo ativo no período. No painel, também são agrupados aqui os status Aprovado, Em Aberto e Pediu Vínculo Institucional.",
        ),
        (
            "Trancado",
            "Matrícula temporariamente suspensa, sem representar conclusão do curso ou cancelamento definitivo.",
        ),
        (
            "Concludente",
            "Estudante que chegou à etapa final do curso, mas ainda não tem a conclusão registrada como formada.",
        ),
        (
            "Formado",
            "Registro que indica conclusão do curso, pelo status “Concluiu” ou por uma data de conclusão preenchida.",
        ),
        (
            "Abandono",
            "Matrícula cujo status indica abandono ou desistência sem conclusão do curso.",
        ),
        (
            "Cancelado",
            "Matrícula encerrada por cancelamento. O gráfico reúne cancelamentos voluntários e compulsórios nesta situação.",
        ),
        (
            "Egresso com êxito",
            "Estudante que concluiu o curso; corresponde à situação Formado nos resumos do painel.",
        ),
        (
            "Egresso sem êxito",
            "Matrícula encerrada por abandono, desistência ou cancelamento, sem conclusão do curso. Cancelamentos sem indicação do tipo também entram nesta contagem.",
        ),
        (
            "Outros",
            "Status que não corresponde às categorias reconhecidas pelo painel; não é contado como matrícula ativa.",
        ),
    ]
    itens_html = "".join(
        f'<article class="legend-item"><h3>{termo}</h3><p>{descricao}</p></article>'
        for termo, descricao in explicacoes
    )

    st.title("Legenda")
    st.markdown(
        "Termos e situações usados nas tabelas e nos gráficos do painel.",
    )
    st.markdown(
        f'<div class="legend-grid">{itens_html}</div>',
        unsafe_allow_html=True,
    )
