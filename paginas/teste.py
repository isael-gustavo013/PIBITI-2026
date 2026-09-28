"""Painel experimental de resumo geral dos alunos."""

import streamlit as st


def renderizar(dados):
    resumo = dados["resumo_alunos"]
    medidas = [
        ("Total", resumo["total"], True),
        ("Alunos ativos · feminino", resumo["ativos"]["Feminino"], False),
        ("Alunos ativos · masculino", resumo["ativos"]["Masculino"], False),
        ("Alunos com êxito · feminino", resumo["com_exito"]["Feminino"], False),
        ("Alunos com êxito · masculino", resumo["com_exito"]["Masculino"], False),
        ("Alunos sem êxito", resumo["sem_exito"], False),
    ]
    total = resumo["total"] or 1
    metricas_html = "".join(
        '<div class="enrollment-metric{}"><div class="enrollment-label">{}</div>'
        '<div class="enrollment-value">{}</div><div class="enrollment-percent">{:.1f}%</div></div>'.format(
            " enrollment-total" if principal else "",
            rotulo,
            f"{valor:,}".replace(",", "."),
            valor / total * 100,
        )
        for rotulo, valor, principal in medidas
    )
    st.markdown(
        '<section class="enrollment-panel"><div class="enrollment-panel-title">Alunos</div>'
        f'<div class="enrollment-panel-grid">{metricas_html}</div>'
        f'<div class="enrollment-note">Total de pessoas únicas da planilha. '
        f'{resumo["cancelamento_voluntario"]} cancelamentos voluntários estão no total; '
        '“sem êxito” reúne desistências e cancelamentos compulsórios.</div></section>',
        unsafe_allow_html=True,
    )
