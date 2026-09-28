import base64
from pathlib import Path

import streamlit as st

_logo_path = Path(__file__).resolve().parents[1] / "assets" / "ifce_logo.png"
_logo_data = base64.b64encode(_logo_path.read_bytes()).decode("ascii")


def renderizar(navegar):
    st.markdown(
        '<section class="home-hero">'
        f'<div class="home-brand"><img class="home-brand-logo" src="data:image/png;base64,{_logo_data}" '
        'alt="Instituto Federal do Ceará"></div>'
        '<div class="home-hero-copy"><div class="home-eyebrow">Painel de pesquisa</div>'
        '<h1>Observatório de<br>estudantes do PPGCC</h1>'
        '<p>Uma visão da trajetória anual de estudantes ativos</p></div>'
        '<div class="home-visual" aria-hidden="true"><span>PPGCC</span></div>'
        '</section>',
        unsafe_allow_html=True,
    )

    destinos = [
        (":material/dashboard:", "Visão geral", "Visão geral"),
        (":material/bar_chart:", "Gráfico de barras", "Gráfico de barras"),
        (":material/science:", "TESTE", "TESTE"),
    ]
    st.markdown('<div class="home-nav-heading">Explore os dados</div>', unsafe_allow_html=True)
    colunas = st.columns(3, gap="medium")
    for coluna, (icone, titulo, destino) in zip(colunas, destinos):
        with coluna:
            st.button(
                titulo,
                key=f"abrir-{destino}",
                icon=icone,
                use_container_width=True,
                type="primary",
                on_click=navegar,
                args=(destino,),
            )
