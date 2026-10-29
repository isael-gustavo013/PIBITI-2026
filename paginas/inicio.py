"""Capa inicial do painel e navegação pelas seções."""

import base64
from pathlib import Path

import streamlit as st
import ppconfig as config

ASSETS = Path(__file__).resolve().parents[1] / "assets"
LOGO = base64.b64encode((ASSETS / "ifce_logo.png").read_bytes()).decode("ascii")
FOTO = base64.b64encode((ASSETS / "estudante_destaque.webp").read_bytes()).decode("ascii")

DESTINOS = [
    (":material/chat_bubble:", "Apresentação"),
    (":material/menu_book:", "Legenda"),
    (":material/dashboard:", "Visão geral"),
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

/* Faixa de acesso, com a ponta alinhada ao corte diagonal da foto. */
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
    cursor: pointer;
}
.faixa-conteudo {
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
.home-faixa:hover .faixa-conteudo { background: #1F7A34; }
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
.modo-login .home-faixa,
.modo-menu .home-faixa { visibility: hidden; }

/* O widget transparente torna a faixa clicável pelo Streamlit. */
.st-key-abrir-acesso {
    position: fixed;
    z-index: 5;
    top: 58%;
    left: 0;
    width: 77.31%;
    height: 30%;
    clip-path: polygon(0 0, 91.31% 0, 100% 100%, 0 100%);
}
.st-key-abrir-acesso > div,
.st-key-abrir-acesso [data-testid="stButton"] { width: 100%; height: 100%; }
.st-key-abrir-acesso button {
    width: 100% !important;
    height: 100% !important;
    min-height: 0 !important;
    opacity: 0 !important;
    cursor: pointer;
}

/* Formulário e seções ocupam a região da faixa. */
.st-key-login-painel {
    position: fixed;
    z-index: 7;
    top: 58%;
    left: 0;
    width: 77.31%;
    height: 30%;
    overflow: hidden;
    box-sizing: border-box;
    padding: .8rem 10% .8rem 2rem;
    color: #FFFFFF;
    background: #185F28;
    clip-path: polygon(0 0, 91.31% 0, 100% 100%, 0 100%);
}
.st-key-login-painel h3,
.st-key-login-painel p,
.st-key-login-painel label { color: #FFFFFF !important; }
.st-key-login-painel h3 { margin: 0 0 .25rem; font-size: 1.05rem; }
.st-key-login-painel [data-testid="stForm"] {
    padding: 0 !important;
    border: 0 !important;
}
.st-key-login-painel [data-testid="stTextInput"] { margin-bottom: .35rem; }
.st-key-login-painel input { min-height: 2.2rem; }
.st-key-login-painel button {
    min-height: 2.2rem !important;
    height: 2.2rem !important;
    background: #FFFFFF !important;
    color: #185F28 !important;
}
.st-key-login-painel button * { color: #185F28 !important; }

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
    grid-template-columns: repeat(2, minmax(0, 1fr)) !important;
    grid-auto-rows: min-content;
    align-content: center;
    gap: .6rem .8rem !important;
    padding: 1rem 7% 1rem 2rem !important;
    pointer-events: auto;
    background: #185F28;
}
.st-key-opcoes > div { width: 100%; }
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
    height: 54px !important;
    min-height: 54px !important;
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
.st-key-fechar-menu {
    position: fixed;
    z-index: 8;
    top: calc(58% + .45rem);
    right: 10%;
}
.st-key-fechar-menu button {
    width: 2.2rem !important;
    min-height: 2.2rem !important;
    height: 2.2rem !important;
    padding: 0 !important;
    background: transparent !important;
    border: 1px solid rgba(255,255,255,.75) !important;
    color: #FFFFFF !important;
}

@media (max-width: 700px) {
    /* O Streamlit transforma cada widget em um bloco posicionado próprio.
       Remova esse contexto para o hero absoluto continuar ancorado na tela. */
    [data-testid="stElementContainer"]:has(.home-hero) {
        position: static !important;
    }
    html, body {
        height: auto !important;
        min-height: 100dvh;
        overflow-x: hidden !important;
        overflow-y: auto !important;
    }
    [data-testid="stApp"],
    [data-testid="stMain"] {
        position: relative !important;
        inset: auto !important;
        width: 100%;
        height: auto !important;
        min-height: 100dvh;
        overflow: visible !important;
    }
    #root,
    [data-testid="stScreencast"],
    [data-testid="stAppViewContainer"] {
        position: relative !important;
        inset: auto !important;
        width: 100%;
        height: auto !important;
        min-height: 100dvh;
        overflow: visible !important;
    }
    section.main { height: auto !important; min-height: 100dvh; overflow: visible !important; }
    [data-testid="stMainBlockContainer"],
    .block-container {
        min-height: 100dvh;
        height: auto !important;
        padding: calc(50dvh - 3rem) 1rem 2rem !important;
        box-sizing: border-box;
    }
    .home-hero {
        position: absolute;
        inset: 0 0 auto;
        height: 50dvh;
    }
    .home-brand { top: .8rem; left: 1rem; }
    .home-brand-logo { height: 68px; }
    .home-photo, .home-hero::before {
        left: 52%;
        width: 48%;
        clip-path: none;
    }
    .home-hero-copy {
        top: 36%; left: 1rem; width: calc(52% - 1rem); max-width: none;
    }
    .home-eyebrow { font-size: .62rem; letter-spacing: .08em; }
    .home-hero-copy h1 { font-size: clamp(1.3rem, 5vw, 1.65rem); }
    .home-hero-copy p { font-size: .82rem; line-height: 1.35; }
    .home-faixa { display: none; }
    .st-key-abrir-acesso,
    .st-key-login-painel,
    .st-key-opcoes {
        position: relative;
        inset: auto;
        width: auto;
        height: auto;
        margin: 0 0 1rem;
        clip-path: none;
    }
    .st-key-abrir-acesso > div,
    .st-key-abrir-acesso [data-testid="stButton"] { height: auto; }
    .st-key-abrir-acesso button {
        position: relative;
        min-height: 3rem !important;
        height: 3rem !important;
        opacity: 1 !important;
        background: #185F28 !important;
        color: #FFFFFF !important;
    }
    .st-key-abrir-acesso button * { color: #FFFFFF !important; }
    .st-key-login-painel {
        padding: 1rem;
        border-radius: 12px;
        overflow: visible;
    }
    .st-key-login-painel h3 { font-size: 1.05rem; }
    .st-key-login-painel [data-testid="stHorizontalBlock"] {
        flex-direction: column;
        gap: .35rem;
    }
    .st-key-login-painel [data-testid="column"] {
        width: 100% !important;
        min-width: 100% !important;
        flex: 1 1 100% !important;
    }
    .st-key-opcoes {
        grid-template-columns: repeat(2, minmax(0, 1fr)) !important;
        gap: .5rem !important;
        padding: 1rem !important;
        border-radius: 12px;
    }
    .st-key-opcoes button {
        height: auto !important;
        min-height: 3.25rem !important;
        white-space: normal !important;
    }
    .st-key-opcoes button * { font-size: .82rem; }
    .st-key-fechar-menu {
        position: relative;
        inset: auto;
        display: flex;
        justify-content: flex-end;
        margin: -.65rem 0 1rem;
    }
}
@media (max-width: 380px) {
    .home-brand-logo { height: 58px; }
    .home-hero-copy { top: 35%; width: calc(52% - 1rem); }
    .home-hero-copy h1 { font-size: 1.25rem; }
    .home-hero-copy p { font-size: .76rem; }
    .st-key-opcoes { grid-template-columns: 1fr !important; }
}
@media (min-width: 701px) and (max-height: 600px) {
    .home-brand-logo { height: 78px; }
    .home-hero-copy { top: 24%; }
    .home-hero-copy h1 { font-size: clamp(1.7rem, min(3.3vw, 5.5dvh), 2.6rem); }
    .home-hero-copy p { font-size: 1rem; }
    .home-faixa,
    .st-key-abrir-acesso { top: 62%; }
    .st-key-login-painel,
    .st-key-opcoes {
        top: 48%;
        height: 48%;
        max-height: 48dvh;
    }
    .st-key-login-painel { overflow-y: auto; padding-top: .45rem; padding-bottom: .45rem; }
    .st-key-opcoes { padding-top: .65rem !important; padding-bottom: .65rem !important; }
    .st-key-fechar-menu { top: calc(48% + .45rem); }
}
</style>

<section class="home-hero __ESTADO__">
    <img class="home-photo" src="data:image/webp;base64,__FOTO__"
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
    <div class="home-faixa">
        <div class="faixa-conteudo">
            <span class="faixa-texto">
                <span class="faixa-mark" aria-hidden="true">↗</span>
                <span class="faixa-titulo">
                    <strong>Indicadores acadêmicos<br>do PPGCC</strong>
                    <small>Toque para entrar e explorar os dados</small>
                </span>
            </span>
        </div>
    </div>
</section>
"""


def renderizar(navegar):
    st.session_state.setdefault("autenticado", False)
    st.session_state.setdefault("login_aberto", False)
    st.session_state.setdefault("menu_aberto", False)

    if st.session_state["autenticado"]:
        estado = "modo-menu" if st.session_state["menu_aberto"] else "modo-inicial"
    else:
        estado = "modo-login" if st.session_state["login_aberto"] else "modo-inicial"

    st.markdown(
        HERO.replace("__FOTO__", FOTO)
        .replace("__LOGO__", LOGO)
        .replace("__ESTADO__", estado),
        unsafe_allow_html=True,
    )

    if not st.session_state["autenticado"] and not st.session_state["login_aberto"]:
        with st.container(key="abrir-acesso"):
            if st.button("Abrir login", key="acionar-acesso", use_container_width=True):
                st.session_state["login_aberto"] = True
                st.rerun()

    if not st.session_state["autenticado"] and st.session_state["login_aberto"]:
        with st.container(key="login-painel"):
            st.markdown("### Acesso ao painel")
            with st.form("formulario-login"):
                col_usuario, col_senha = st.columns(2)
                with col_usuario:
                    usuario = st.text_input("Usuário", key="login-usuario")
                with col_senha:
                    senha = st.text_input("Senha", type="password", key="login-senha")
                col_entrar, col_cancelar = st.columns(2)
                with col_entrar:
                    entrar = st.form_submit_button("Entrar", use_container_width=True)
                with col_cancelar:
                    cancelar = st.form_submit_button("Cancelar", use_container_width=True)

            if entrar:
                if usuario == config.TEST_LOGIN_USUARIO and senha == config.TEST_LOGIN_SENHA:
                    st.session_state["autenticado"] = True
                    st.session_state["login_aberto"] = False
                    st.session_state["menu_aberto"] = True
                    st.rerun()
                else:
                    st.toast("Senha ou usuário incorreto", icon="⚠️")

            if cancelar:
                st.session_state["login_aberto"] = False
                st.rerun()

    if st.session_state["autenticado"] and not st.session_state["menu_aberto"]:
        with st.container(key="abrir-acesso"):
            if st.button("Abrir seções", key="acionar-acesso", use_container_width=True):
                st.session_state["menu_aberto"] = True
                st.rerun()

    if st.session_state["autenticado"] and st.session_state["menu_aberto"]:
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
        with st.container(key="fechar-menu"):
            if st.button("✕", key="fechar-secoes", help="Fechar seções"):
                st.session_state["menu_aberto"] = False
                st.rerun()
