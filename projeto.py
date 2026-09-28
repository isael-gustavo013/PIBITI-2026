"""Ponto de entrada e navegação do painel Streamlit."""

import importlib
import base64
from pathlib import Path

import streamlit as st

import ppconfig as config
import dados as modulo_dados
import graficos as modulo_graficos
from paginas import estudantes, inicio, teste, visao_geral

config = importlib.reload(config)
modulo_dados = importlib.reload(modulo_dados)
modulo_graficos = importlib.reload(modulo_graficos)
estudantes = importlib.reload(estudantes)
inicio = importlib.reload(inicio)
visao_geral = importlib.reload(visao_geral)
_logo_path = Path(__file__).resolve().parent / "assets" / "ifce_logo.png"
_logo_data = base64.b64encode(_logo_path.read_bytes()).decode("ascii")


def navegar(destino):
    st.session_state.pagina = destino
    st.session_state.menu_aberto = False


def alternar_menu():
    st.session_state.menu_aberto = not st.session_state.get("menu_aberto", False)


def fechar_menu():
    st.session_state.menu_aberto = False


st.set_page_config(
    page_title=config.SITE_CONFIG["title"],
    page_icon=config.SITE_CONFIG["icon"],
    layout=config.SITE_CONFIG["layout"],
)

if "pagina" not in st.session_state:
    st.session_state.pagina = "Início"
elif st.session_state.pagina == "Gráfico de linha":
    st.session_state.pagina = "Visão geral"
if "menu_aberto" not in st.session_state:
    st.session_state.menu_aberto = False
pagina_inicial = st.session_state.pagina == "Início"
menu_aberto = st.session_state.menu_aberto

verde = config.THEME["primary"]
vermelho = config.THEME["secondary"]
verde_escuro = config.THEME.get("dark", verde)
fundo = config.THEME["background"]
superficie = config.THEME.get("surface", "#ffffff")

st.markdown(
    f"""
    <style>
    .stApp {{ background: {fundo}; color: {config.THEME['text']}; }}
    [data-testid="stHeader"] {{ background: transparent; }}
    [data-testid="stSidebar"] {{ position: fixed !important; inset: 0 auto 0 0 !important;
        z-index: 10002; width: min(max(50vw, 270px), 380px) !important;
        min-width: min(max(50vw, 270px), 380px) !important;
        max-width: min(max(50vw, 270px), 380px) !important; height: 100vh !important;
        transform: translateX({'0' if menu_aberto else '-105%'});
        visibility: {'visible' if menu_aberto else 'hidden'};
        transition: transform .22s ease, visibility .22s ease; }}
    [data-testid="stSidebarCollapsedControl"] {{ display: none !important; }}
    [data-testid="stSidebarHeader"] {{ display: none; }}
    [data-testid="stSidebar"] > div {{ background: {verde_escuro}; border-right: 0; }}
    [data-testid="stSidebar"] [data-testid="stSidebarContent"] {{ padding: .8rem .75rem; }}
    [data-testid="stSidebar"] [data-testid="stImage"] {{
        background: white; border-radius: 10px; padding: .45rem; margin: .2rem 0 .8rem;
    }}
    [data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3, [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] li {{ color: white !important; }}
    [data-testid="stSidebar"] [data-testid="stButton"] {{ margin: .35rem 0; }}
    [data-testid="stSidebar"] [data-testid="stButton"] > button {{
        height: 52px; min-height: 52px; padding: 0 .8rem; border: 0;
        border-left: 5px solid transparent; border-radius: 7px;
        width: 100%; pointer-events: auto; cursor: pointer;
        background: transparent; color: white; box-shadow: none; justify-content: flex-start;
    }}
    [data-testid="stSidebar"] [data-testid="stButton"] > button p {{ font-size: .95rem; }}
    [data-testid="stSidebar"] [data-testid="stButton"] > button[kind="secondary"] p,
    [data-testid="stSidebar"] [data-testid="stButton"] > button[kind="secondary"] span[data-testid="stIconMaterial"] {{
        color: #17372c !important;
    }}
    [data-testid="stSidebar"] [data-testid="stButton"] > button span[data-testid="stIconMaterial"] {{
        color: white; font-size: 1.65rem !important;
    }}
    [data-testid="stSidebar"] [data-testid="stButton"] > button:hover {{
        background: #176b43; color: white; border-left-color: #f5c400;
    }}
    [data-testid="stSidebar"] [data-testid="stButton"] > button[kind="primary"] {{
        background: #176b43; color: white; border-left-color: #f5c400;
    }}
    [data-testid="stSidebar"] [data-testid="stButton"] > button[kind="primary"] p {{
        color: white !important;
    }}
    .st-key-alternar-navegacao [data-testid="stButton"] > button {{
        width: 100%; min-height: 56px; cursor: pointer; pointer-events: auto;
    }}
    .st-key-fechar-navegacao [data-testid="stButton"] > button {{
        width: 100%; min-height: 60px; cursor: pointer; pointer-events: auto;
    }}
    .st-key-dismiss-outside {{ position: fixed !important; inset: 0 !important;
        z-index: 10001 !important; width: 100vw !important; height: 100vh !important; }}
    .st-key-dismiss-outside [data-testid="stButton"] {{ width: 100%; height: 100%; }}
    .st-key-dismiss-outside [data-testid="stButton"] > button {{
        position: fixed; inset: 0; width: 100vw; height: 100vh !important;
        min-height: 100vh !important; padding: 0; border: 0; border-radius: 0;
        background: transparent !important; color: transparent !important;
        backdrop-filter: blur(3px); -webkit-backdrop-filter: blur(3px);
        box-shadow: none; font-size: 0; cursor: default;
    }}
    .st-key-dismiss-outside [data-testid="stButton"] > button:hover,
    .st-key-dismiss-outside [data-testid="stButton"] > button:focus {{
        background: transparent !important; color: transparent !important;
        backdrop-filter: blur(3px); -webkit-backdrop-filter: blur(3px); box-shadow: none;
    }}
    .block-container {{ max-width: 1500px; padding-top: 1.4rem; padding-bottom: 3rem; }}
    .dashboard-banner {{
        background: linear-gradient(115deg, {verde_escuro} 0%, {verde} 72%, #15966a 100%);
        border-radius: 18px; border-bottom: 7px solid {vermelho}; color: white;
        padding: 1.8rem 2.2rem; margin-bottom: 1.5rem;
        box-shadow: 0 10px 24px rgba(18, 62, 48, .16);
    }}
    .dashboard-banner .eyebrow {{ color: #cde8d8; font-size: .78rem; font-weight: 700;
        letter-spacing: .15em; text-transform: uppercase; margin: 0 0 .55rem; }}
    .dashboard-banner h1 {{ color: white; font-size: 2.25rem; margin: 0; }}
    .dashboard-banner p {{ color: #e4f3e9; margin: .45rem 0 0; }}
    .home-hero {{ position: relative; isolation: isolate; overflow: hidden;
        min-height: 365px; margin: 0 0 1.2rem; padding: 1.2rem 1.5rem;
        border-radius: 14px; background: #fff; }}
    .home-hero::before {{ content: ""; position: absolute; inset: 0 0 0 53%; z-index: -2;
        background: radial-gradient(ellipse at 80% 42%, #73927a 0%, #315c43 46%, #123e30 100%);
        clip-path: polygon(28% 0, 100% 0, 100% 100%, 51% 100%); }}
    .home-hero::after {{ content: ""; position: absolute; inset: 0 20% 0 48%; z-index: -1;
        background: #f08a00; clip-path: polygon(46% 0, 58% 0, 100% 100%, 87% 100%); }}
    .home-brand {{ display: flex; align-items: center; gap: .55rem;
        color: #27352d; font-size: .68rem; font-weight: 800; line-height: 1.15; }}
    .home-brand-logo {{ display: block; height: 72px; width: auto; padding: 0;
        object-fit: contain; background: transparent; border-radius: 0; }}
    .home-hero-copy {{ position: absolute; left: 1.6rem; bottom: 2.2rem; max-width: 51%; }}
    .home-eyebrow {{ color: {verde}; font-size: .76rem; font-weight: 800;
        letter-spacing: .13em; text-transform: uppercase; margin-bottom: .45rem; }}
    .home-hero-copy h1 {{ color: #3e3737; font-size: clamp(2rem, 3.3vw, 3.1rem);
        line-height: 1.08; margin: 0 0 .55rem; }}
    .home-hero-copy p {{ color: #514949; font-size: 1.05rem; margin: 0; }}
    .home-visual {{ position: absolute; inset: 0 0 0 65%; display: flex;
        align-items: center; justify-content: center; color: rgba(255,255,255,.28);
        font-size: clamp(2rem, 5vw, 4.5rem); font-weight: 900; letter-spacing: .13em; }}
    .home-nav-heading {{ color: #3e3737; font-size: .95rem; font-weight: 700; margin: .2rem 0 .55rem; }}
    div[data-testid="stButton"] > button {{
        background: {verde_escuro}; border: 0; border-radius: 3px;
        width: 100%; height: 68px; min-height: 68px; padding: 0 .5rem;
        display: flex; align-items: center; justify-content: center;
        white-space: nowrap; color: white; font-size: .92rem;
        font-weight: 700; box-shadow: none;
    }}
    div[data-testid="stButton"] > button:hover {{ background: {verde};
        color: white; border: 0; }}
    @media (max-width: 700px) {{
        .home-hero {{ min-height: 320px; }}
        .home-hero::before {{ inset: 0 0 0 68%; }}
        .home-hero::after {{ display: none; }}
        .home-hero-copy {{ max-width: 68%; left: 1rem; bottom: 1.5rem; }}
        .home-hero-copy h1 {{ font-size: 1.8rem; }}
        .home-visual {{ display: none; }}
    }}
    .research-intro {{ background: white; border-left: 7px solid {vermelho};
        border-radius: 14px; padding: 1.5rem 1.7rem; margin: 1rem 0 1.4rem;
        box-shadow: 0 5px 18px rgba(24, 58, 42, .06); }}
    .research-intro h2 {{ color: #153e2f; margin-top: 0; }}
    .research-intro p {{ color: #52665b; font-size: 1.02rem; line-height: 1.7; }}
    .section-label {{ color: {verde}; font-size: .78rem; font-weight: 800;
        letter-spacing: .12em; text-transform: uppercase; margin: .2rem 0 .8rem; }}
    .summary-card {{ background: {superficie}; border: 1px solid #e0eae3;
        border-top: 5px solid {verde}; border-radius: 13px; padding: 1rem 1.2rem;
        min-height: 105px; box-shadow: 0 5px 16px rgba(24, 58, 42, .06); }}
    .summary-card.red {{ border-top-color: {vermelho}; }}
    .summary-card .label {{ color: #63776b; font-size: .82rem; font-weight: 600; }}
    .summary-card .value {{ color: #153e2f; font-size: 1.8rem; font-weight: 800; margin-top: .35rem; }}
    .enrollment-panel {{ background: white; border: 1px solid #b7c9bc;
        border-radius: 13px; overflow: hidden; margin: .4rem 0 1.5rem; }}
    .enrollment-panel-title {{ background: #17602f; color: white; padding: .45rem .8rem;
        font-size: 1.25rem; font-weight: 700; }}
    .enrollment-panel-grid {{ display: grid; grid-template-columns: repeat(6, minmax(0, 1fr)); }}
    .enrollment-metric {{ text-align: center; padding: .85rem .35rem .65rem;
        border-right: 1px solid #e1e8e3; min-height: 108px; }}
    .enrollment-metric:last-child {{ border-right: 0; }}
    .enrollment-label {{ color: #34443a; font-size: .76rem; min-height: 2.2em; }}
    .enrollment-value {{ color: #262c28; font-size: 1.35rem; font-weight: 700; }}
    .enrollment-percent {{ margin-top: .8rem; color: #303832; font-size: .92rem; }}
    .enrollment-total {{ background: #e6e8e9; }}
    .enrollment-note {{ color: #63776b; font-size: .78rem; padding: .15rem .8rem .65rem; }}
    @media (max-width: 800px) {{ .enrollment-panel-grid {{ grid-template-columns: repeat(3, minmax(0, 1fr)); }}
        .enrollment-metric:nth-child(3n) {{ border-right: 0; }} }}
    [data-testid="stVerticalBlockBorderWrapper"] {{ background: white;
        border-radius: 14px; border-color: #e0eae3;
        box-shadow: 0 5px 18px rgba(24, 58, 42, .05); }}
    h2, h3 {{ color: #153e2f; }}
    </style>
    """,
    unsafe_allow_html=True,
)

if not pagina_inicial:
    st.markdown(
        '<section class="home-hero">'
        f'<div class="home-brand"><img class="home-brand-logo" src="data:image/png;base64,{_logo_data}" '
        'alt="Instituto Federal do Ceará"></div>'
        '<div class="home-hero-copy"><div class="home-eyebrow">Painel de indicadores</div>'
        '<h1>Observatório de<br>estudantes do PPGCC</h1>'
        '<p>Evolução anual de estudantes ativos por sexo</p></div>'
        '<div class="home-visual" aria-hidden="true"><span>PPGCC</span></div>'
        '</section>',
        unsafe_allow_html=True,
    )

try:
    dados = modulo_dados.carregar_dados()
except Exception as erro:
    st.error(f"Não foi possível carregar e preparar os dados: {erro}")
    st.stop()

pagina = st.session_state.pagina
if menu_aberto:
    st.button("Fechar navegação", key="dismiss-outside", on_click=fechar_menu)
if not menu_aberto:
    coluna_menu, _ = st.columns([1.2, 7])
    with coluna_menu:
        st.button(
            "Navegação",
            key="alternar-navegacao",
            icon=":material/menu:",
            type="primary",
            use_container_width=True,
            on_click=alternar_menu,
        )
navegacao = [
    ("Início", ":material/home:"),
    ("Visão geral", ":material/dashboard:"),
    ("Gráfico de barras", ":material/bar_chart:"),
    ("TESTE", ":material/science:"),
]
with st.sidebar:
    st.image(str(_logo_path), width=250)
    st.button(
        "Fechar navegação",
        key="fechar-navegacao",
        icon=":material/close:",
        type="primary",
        use_container_width=True,
        on_click=fechar_menu,
    )
    for destino, icone in navegacao:
        st.button(
            destino,
            key=f"navegar-{destino}",
            help=destino,
            icon=icone,
            type="primary" if pagina == destino else "secondary",
            use_container_width=True,
            on_click=navegar,
            args=(destino,),
        )
pagina = st.session_state.pagina

cores = {
    "Feminino": vermelho,
    "Masculino": verde,
    "Não informado": config.THEME.get("muted", "#63776b"),
}

if pagina == "Início":
    inicio.renderizar(navegar)
elif pagina == "Visão geral":
    visao_geral.renderizar(dados, verde, cores)
elif pagina == "Gráfico de barras":
    estudantes.renderizar(dados, cores, "barras")
elif pagina == "TESTE":
    teste.renderizar(dados)
