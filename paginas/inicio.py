"""Capa inicial do painel e navegação pelas seções."""

import base64
from pathlib import Path

import streamlit as st

ASSETS = Path(__file__).resolve().parents[1] / "assets"
LOGO = base64.b64encode((ASSETS / "ifce_logo.png").read_bytes()).decode("ascii")
FOTO = base64.b64encode((ASSETS / "estudante_destaque.jpg").read_bytes()).decode("ascii")

DESTINOS = [
    (":material/chat_bubble:", "Apresentação"),
    (":material/menu_book:", "Legenda"),
    (":material/dashboard:", "Visão geral"),
    (":material/bar_chart:", "Gráfico de barras"),
    (":material/fact_check:", "Situação de Matrícula"),
]

# Estilos específicos da capa; as áreas de menu são widgets Streamlit nativos.
HERO = """
<style>
html, body,
[data-testid="stApp"],
[data-testid="stMain"],
section.main {
    overflow: hidden !important;
    height: 100dvh !important;
}
[data-testid="stMainBlockContainer"],
.block-container {
    width: 100% !important;
    max-width: 100% !important;
    padding: 0 !important;
}
[data-testid="stHeader"] { background: transparent !important; }

.home-hero {
    position: fixed;
    z-index: 0;
    inset: 0;
    isolation: isolate;
    overflow: hidden;
    background: #FFFFFF;
    font-family: "Segoe UI", Arial, sans-serif;
}
.home-photo {
    position: absolute;
    z-index: -2;
    top: 0;
    bottom: 0;
    left: 40%;
    width: 80%;
    height: 100%;
    object-fit: cover;
    object-position: center;
    clip-path: polygon(22% 0, 100% 0, 100% 100%, 50% 100%);
}
.home-hero::before {
    content: "";
    position: absolute;
    z-index: -1;
    top: 0;
    bottom: 0;
    left: 40%;
    width: 80%;
    background: #C3FFBF;
    opacity: .4;
    clip-path: polygon(22% 0, 100% 0, 100% 100%, 50% 100%);
}
.home-brand { position: absolute; z-index: 2; top: 1rem; left: 2rem; }
.home-brand-logo {
    display: block;
    height: 106px;
    width: auto;
    object-fit: contain;
    filter: drop-shadow(0 0 1px #000000);
}
.home-hero-copy {
    position: absolute;
    z-index: 2;
    top: 28%;
    left: 2rem;
    max-width: 53%;
}
.home-eyebrow {
    margin-bottom: .45rem;
    color: #185F28;
    font-size: .76rem;
    font-weight: 800;
    letter-spacing: .13em;
    text-transform: uppercase;
}
.home-hero-copy h1 {
    margin: 0 0 .55rem;
    padding: 0;
    color: #000000;
    font-size: clamp(2rem, min(3.3vw, 6dvh), 3.1rem);
    line-height: 1.08;
}
.home-hero-copy p { margin: 0; color: #585C5D; font-size: 1.25rem; }

/* Faixa expansível, com a ponta alinhada ao corte diagonal da foto. */
.home-faixa {
    position: absolute;
    z-index: 1;
    top: 58%;
    left: 0;
    width: 77.31%;
    height: 30%;
    margin: 0;
    padding: 0;
    border: 0;
    background: none;
    clip-path: polygon(0 0, 91.31% 0, 100% 100%, 0 100%);
}
.home-faixa summary {
    position: relative;
    display: flex;
    align-items: center;
    justify-content: center;
    height: 100%;
    padding: 0 7% 0 1rem;
    box-sizing: border-box;
    list-style: none;
    cursor: pointer;
    color: #FFFFFF;
    background: #185F28;
    user-select: none;
    -webkit-tap-highlight-color: transparent;
    transition: background .2s ease;
}
.home-faixa summary::-webkit-details-marker { display: none; }
.home-faixa summary::marker { content: ""; }
.home-faixa summary:hover { background: #1F7A34; }
.faixa-texto {
    display: flex;
    align-items: center;
    gap: 1rem;
    transition: opacity .25s ease, transform .25s ease;
}
.faixa-mark {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 3rem;
    height: 3rem;
    flex: 0 0 auto;
    border: 2px solid #FFFFFF;
    border-radius: 50%;
    font-size: 1.3rem;
    font-weight: 700;
}
.faixa-titulo { display: flex; flex-direction: column; gap: .3rem; }
.faixa-titulo strong { font-size: 1.2rem; line-height: 1.25; }
.faixa-titulo small { font-size: .8rem; opacity: .85; }
.home-faixa[open] .faixa-texto {
    opacity: 0;
    transform: translateY(-10px);
}
.faixa-fechar {
    position: absolute;
    top: .7rem;
    right: 9%;
    font-size: 1rem;
    opacity: 0;
    transition: opacity .3s ease .15s;
}
.home-faixa[open] .faixa-fechar { opacity: 1; }

/* Botões Streamlit posicionados sobre a faixa quando ela está aberta. */
.st-key-opcoes {
    position: fixed;
    z-index: 5;
    top: 58%;
    left: 0;
    width: 77.31%;
    height: 30%;
    clip-path: polygon(0 0, 91.31% 0, 100% 100%, 0 100%);
    box-sizing: border-box;
    display: grid !important;
    grid-template-columns: repeat(3, 1fr) !important;
    grid-auto-rows: min-content;
    align-content: center;
    gap: .6rem .8rem !important;
    padding: 1rem 7% 1rem 2rem !important;
    pointer-events: none;
    visibility: hidden;
    transition: visibility 0s linear .35s;
}
body:has(.home-faixa[open]) .st-key-opcoes {
    visibility: visible;
    transition-delay: 0s;
}
.st-key-opcoes > div {
    width: 100%;
    opacity: 0;
    transform: translateY(12px);
    transition: opacity .3s ease, transform .3s ease;
}
body:has(.home-faixa[open]) .st-key-opcoes > div {
    opacity: 1;
    transform: none;
}
body:has(.home-faixa[open]) .st-key-opcoes > div:nth-child(1) { transition-delay: .10s; }
body:has(.home-faixa[open]) .st-key-opcoes > div:nth-child(2) { transition-delay: .16s; }
body:has(.home-faixa[open]) .st-key-opcoes > div:nth-child(3) { transition-delay: .22s; }
body:has(.home-faixa[open]) .st-key-opcoes > div:nth-child(4) { transition-delay: .28s; }
body:has(.home-faixa[open]) .st-key-opcoes > div:nth-child(5) { transition-delay: .34s; }
body:has(.home-faixa[open]) .st-key-opcoes > div:nth-child(6) { transition-delay: .40s; }
.st-key-opcoes > div:first-child { grid-column: 1 / -1; }
.st-key-opcoes > div:first-child p {
    margin: 0;
    color: #FFFFFF;
    font-size: .76rem;
    font-weight: 800;
    letter-spacing: .13em;
    text-transform: uppercase;
}
.st-key-opcoes button {
    width: 100% !important;
    pointer-events: auto;
    background: rgba(255, 255, 255, .12) !important;
    border: 1px solid rgba(255, 255, 255, .55) !important;
    border-radius: 6px !important;
    transition: background .2s ease;
}
.st-key-opcoes button * { color: #FFFFFF !important; font-weight: 600; }
.st-key-opcoes button:hover,
.st-key-opcoes button:focus,
.st-key-opcoes button:active { background: #FFFFFF !important; }
.st-key-opcoes button:hover *,
.st-key-opcoes button:focus *,
.st-key-opcoes button:active * { color: #185F28 !important; }

@media (max-width: 700px) {
    .home-brand { top: 1rem; left: 1rem; }
    .home-brand-logo { height: 82px; }
    .home-photo, .home-hero::before {
        left: 56%;
        width: 44%;
        clip-path: none;
    }
    .home-hero-copy { top: 29%; left: 1rem; max-width: 55%; }
    .home-hero-copy h1 { font-size: 1.55rem; }
    .home-hero-copy p { font-size: .9rem; }
    .home-faixa { top: 58%; width: 56%; height: 36%; clip-path: none; }
    .home-faixa summary { padding: 0 .6rem; }
    .faixa-texto { flex-direction: column; gap: .5rem; text-align: center; }
    .faixa-mark { width: 2.4rem; height: 2.4rem; font-size: 1.1rem; }
    .faixa-titulo strong { font-size: .95rem; }
    .faixa-fechar { right: .8rem; }
    .st-key-opcoes {
        top: 58%;
        width: 56%;
        height: 36%;
        grid-template-columns: repeat(2, 1fr) !important;
        gap: .4rem !important;
        padding: .8rem .6rem !important;
    }
    .st-key-opcoes button * { font-size: .72rem; }
}
</style>

<section class="home-hero">
    <img class="home-photo" src="data:image/jpeg;base64,__FOTO__"
         alt="Estudante universitária estudando em uma biblioteca">
    <div class="home-brand">
        <img class="home-brand-logo" src="data:image/png;base64,__LOGO__"
             alt="Instituto Federal do Ceará">
    </div>
    <div class="home-hero-copy">
        <div class="home-eyebrow">Painel de pesquisa</div>
        <h1>Observatório de<br>estudantes do PPGCC</h1>
        <p>Uma visão da trajetória anual de estudantes ativos</p>
    </div>
    <details class="home-faixa">
        <summary>
            <span class="faixa-texto">
                <span class="faixa-mark" aria-hidden="true">↗</span>
                <span class="faixa-titulo">
                    <strong>Indicadores acadêmicos<br>do PPGCC</strong>
                    <small>Toque para explorar os dados</small>
                </span>
            </span>
            <span class="faixa-fechar" aria-hidden="true">✕</span>
        </summary>
    </details>
</section>
"""


def renderizar(navegar):
    st.markdown(
        HERO.replace("__FOTO__", FOTO).replace("__LOGO__", LOGO),
        unsafe_allow_html=True,
    )

    with st.container(key="opcoes"):
        st.markdown("Explore os dados")
        for icone, titulo in DESTINOS:
            st.button(
                titulo,
                key=f"abrir-{titulo}",
                icon=icone,
                use_container_width=True,
                type="primary",
                on_click=navegar,
                args=(titulo,),
            )
