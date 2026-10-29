"""Ponto de entrada e navegação do painel Streamlit."""

import importlib
from pathlib import Path

import streamlit as st

# Módulos que fornecem os dados, gráficos e páginas do painel.
import dados as modulo_dados
import graficos as modulo_graficos
import ppconfig as config
from paginas import estudantes, inicio, legenda, matriculas, visao_geral

# Recarrega os módulos locais para que alterações sejam aplicadas ao reiniciar o app.
config = importlib.reload(config)
modulo_dados = importlib.reload(modulo_dados)
modulo_graficos = importlib.reload(modulo_graficos)
estudantes = importlib.reload(estudantes)
inicio = importlib.reload(inicio)
legenda = importlib.reload(legenda)
visao_geral = importlib.reload(visao_geral)

_logo_path = Path(__file__).resolve().parent / "assets" / "ifce_logo.png"

# Cores do tema usadas nos estilos e nos gráficos.
verde = config.THEME["primary"]
vermelho = config.THEME["secondary"]
azul = config.THEME["blue"]
amarelo = config.THEME["yellow"]
laranja = config.THEME["orange"]
verde_escuro = config.THEME.get("dark", verde)
fundo = config.THEME["background"]
superficie = config.THEME.get("surface", "#ffffff")


def navegar(destino):
    # Abre a página escolhida na navegação nativa do Streamlit.
    st.switch_page(PAGINAS[destino])


def renderizar_estilos():
    # Estilos globais do aplicativo e dos componentes das páginas.
    st.markdown(
        f"""
        <style>
        .stApp, .stApp button, .stApp input, .stApp textarea, .stApp select,
        .stApp [data-testid="stMarkdownContainer"] {{ font-family: "Segoe UI", Arial, sans-serif; }}
        .stApp {{ background: {fundo}; color: {config.THEME['text']}; }}
        [data-testid="stCaptionContainer"] {{ color: #585C5D !important; }}
        .vega-tooltip {{ color: #111827 !important; background: #fff !important;
            border: 1px solid #6b7280 !important; box-shadow: 0 2px 8px rgba(0,0,0,.2) !important; }}
        .vega-tooltip table, .vega-tooltip td, .vega-tooltip th {{ color: #111827 !important; }}
        [data-testid="stHeader"] {{ background: transparent; }}
        [data-testid="stSidebar"] > div {{ background: {verde_escuro}; }}
        [data-testid="stSidebar"] [data-testid="stImage"] {{
            background: transparent; border-radius: 0; padding: 0; margin: .2rem 0 .8rem;
            filter: drop-shadow(0 0 1px #000000);
        }}
        [data-testid="stSidebar"] [data-testid="stButton"] > button {{
            height: 52px; min-height: 52px; justify-content: flex-start;
            background: transparent; color: white; border: 0; border-left: 5px solid transparent;
            border-radius: 7px; box-shadow: none;
        }}
        [data-testid="stSidebar"] [data-testid="stButton"] > button p,
        [data-testid="stSidebar"] [data-testid="stButton"] > button span {{ color: white !important; }}
        [data-testid="stSidebar"] [data-testid="stButton"] > button:hover {{
            background: #247238 !important; border-left-color: {amarelo} !important;
        }}
        [data-testid="stSidebar"] [data-testid="stButton"] > button[kind="primary"] {{
            background: #247238 !important; border-left: 5px solid {amarelo} !important;
        }}
        .block-container {{ max-width: 1280px; padding: 1.5rem 2rem 3rem; }}
        .dashboard-banner {{
            background: {verde_escuro};
            border-radius: 8px; color: white;
            padding: 1.8rem 2.2rem; margin-bottom: 1.5rem;
            box-shadow: 0 10px 24px rgba(18, 62, 48, .16);
        }}
        .dashboard-banner .eyebrow {{ color: #cde8d8; font-size: .78rem; font-weight: 700;
            letter-spacing: .15em; text-transform: uppercase; margin: 0 0 .55rem; }}
        .dashboard-banner h1 {{ color: white; font-size: 2.25rem; margin: 0; }}
        .dashboard-banner p {{ color: #e4f3e9; margin: .45rem 0 0; }}
        div[data-testid="stButton"] > button {{
            background: {verde_escuro}; border: 0; border-radius: 6px;
            width: 100%; height: 68px; min-height: 68px; padding: 0 .5rem;
            display: flex; align-items: center; justify-content: center;
            white-space: nowrap; color: white; font-size: .92rem;
            font-weight: 700; box-shadow: none;
        }}
        div[data-testid="stButton"] > button:hover {{ background: {verde};
            color: white; border: 0; }}
        .research-intro {{ background: #F2F2F2; border-left: 6px solid {verde};
            border-radius: 14px; padding: 1.5rem 1.7rem; margin: 1rem 0 1.4rem;
            box-shadow: 0 5px 18px rgba(24, 58, 42, .06); }}
        .research-intro h2 {{ color: #000000; margin-top: 0; }}
        .research-intro p {{ color: #585C5D; font-size: 1.02rem; line-height: 1.7; }}
        .section-label {{ color: {verde}; font-size: .78rem; font-weight: 800;
            letter-spacing: .12em; text-transform: uppercase; margin: .2rem 0 .8rem; }}
        .summary-card {{ background: {superficie}; border: 1px solid #E0E0E0;
            border-top: 5px solid {verde}; border-radius: 13px; padding: 1rem 1.2rem;
            min-height: 105px; box-shadow: 0 5px 16px rgba(24, 58, 42, .06); }}
        .summary-card.red {{ border-top-color: {vermelho}; }}
        .summary-card.info {{ border-top-color: {azul}; }}
        .summary-card .label {{ color: #63776b; font-size: .82rem; font-weight: 600; }}
        .summary-card .value {{ color: #000000; font-size: 1.8rem; font-weight: 800; margin-top: .35rem; }}
        .enrollment-panel {{ background: white; border: 1px solid #b7c9bc;
            border-radius: 13px; overflow: hidden; margin: .4rem 0 1.5rem; }}
        .enrollment-panel-title {{ background: {verde}; color: white; padding: .45rem .8rem;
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
        .test-summary-table-wrap {{ background: #fff; border: 1px solid {verde};
            border-radius: 11px; overflow: hidden; margin: 0 0 .4rem; }}
        .test-summary-table-wrap h3, .test-chart-title {{ background: {verde}; color: #fff;
            border: 0; border-radius: 0; }}
        .test-summary-table-wrap h3, .test-chart-title {{
            font-size: 1rem; font-weight: 600; line-height: 1.2; margin: 0; padding: .28rem .55rem; }}
    .test-summary-table-wrap {{ padding: 0 !important; }}
    .test-summary-table-wrap .test-summary-table {{
        width: 100%; height: auto; margin: 0 !important; padding: 0 !important;
        border-collapse: collapse; border-spacing: 0; table-layout: fixed; color: #26352d; font-size: .88rem;
    }}
        .test-summary-table th, .test-summary-table td {{
        width: 33.333%; border: 1px solid #d7dfda; padding: .25rem .45rem; text-align: left; }}
        .test-summary-table th {{ color: #68736d; background: #f7f9f7; font-weight: 500; }}
        .test-summary-table td {{ color: #26352d; }}
        .test-summary-table th:first-child, .test-summary-table td:first-child {{ border-left: 0; }}
        .test-summary-table th:last-child, .test-summary-table td:last-child {{ border-right: 0; }}
    .test-summary-table tbody tr:last-child td {{ border-bottom: 0 !important; }}
        .test-chart-title {{ font-size: .95rem; padding: .28rem .55rem; }}
    .st-key-test-chart-panel {{ border: 1px solid {verde} !important;
        border-radius: 12px !important; background: #fff !important;
        padding: 0; overflow: hidden;
    }}
    .legend-grid {{ display: grid; grid-template-columns: repeat(2, minmax(0, 1fr));
        gap: .8rem; margin-top: .8rem; }}
    .legend-item {{ background: #fff; border: 1px solid #c8d8cd;
        border-left: 5px solid {verde}; border-radius: 6px; padding: .8rem 1rem; }}
    .legend-item h3 {{ color: #153e2f; font-size: 1.02rem; margin: 0 0 .3rem; }}
    .legend-item p {{ color: #26352d; line-height: 1.5; margin: 0; }}
    @media (max-width: 700px) {{ .legend-grid {{ grid-template-columns: 1fr; }} }}
        @media (max-width: 850px) {{
            .test-summary-table-wrap h3 {{ font-size: 1rem; }}
        }}
        @media (max-width: 800px) {{ .enrollment-panel-grid {{ grid-template-columns: repeat(3, minmax(0, 1fr)); }}
            .enrollment-metric:nth-child(3n) {{ border-right: 0; }} }}
        [data-testid="stVerticalBlockBorderWrapper"] {{ background: white;
            border-radius: 14px; border-color: #e0eae3;
            box-shadow: 0 5px 18px rgba(24, 58, 42, .05); }}
        h1, h2, h3 {{ color: #000000; }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def carregar_dados():
    # Centraliza o tratamento de erro durante a leitura da planilha.
    try:
        dados = modulo_dados.carregar_dados()
    except Exception as erro:
        st.error(f"Não foi possível carregar e preparar os dados: {erro}")
        st.stop()
    return dados


def renderizar_navegacao(atual):
    # Monta os botões laterais e troca de rota ao selecionar uma seção.
    with st.sidebar:
        st.image(str(_logo_path), width=190)
        for nome, pagina in PAGINAS.items():
            if st.button(
                nome,
                key=f"navegar-{nome}",
                icon=pagina.icon,
                type="primary" if atual.title == nome else "secondary",
                use_container_width=True,
            ):
                st.switch_page(pagina)


def _cores_graficos():
    cores = {
        "Feminino": azul,
        "Masculino": verde,
        "Não informado": config.THEME.get("muted", "#63776b"),
    }
    return cores


def pagina_inicio():
    inicio.renderizar(navegar)


def pagina_apresentacao():
    st.title("Apresentação")
    st.markdown(
        """
        <div class="research-intro">
            <h2>Observatório de estudantes do PPGCC</h2>
            <p>Este painel integra uma pesquisa PIBITI sobre a trajetória de estudantes
            da pós-graduação e a evasão no Programa de Pós-Graduação em Ciência da
            Computação (PPGCC), com análise por sexo.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    objetivo, dados, leitura = st.columns(3, gap="medium")
    with objetivo:
        st.subheader("Objetivo")
        st.write(
            "Acompanhar indicadores de matrícula, permanência, conclusão e saída "
            "para apoiar a leitura da trajetória acadêmica dos estudantes."
        )
    with dados:
        st.subheader("Dados e recortes")
        st.write(
            "Os gráficos anuais contam estudantes únicos por ano e apresentam "
            "recortes por sexo e cor/raça quando essa informação está disponível. "
            "A página de situação conta registros de matrícula."
        )
    with leitura:
        st.subheader("Como interpretar")
        st.write(
            "As contagens anuais representam presença na trajetória registrada, "
            "não uma taxa de evasão. Consulte a Legenda para as definições de cada "
            "situação; dados ausentes ou não reconhecidos aparecem como Outros."
        )
    st.info(
        "Os dados são apresentados de forma agregada. As categorias refletem os "
        "status e as datas existentes na planilha de origem."
    )


def pagina_legenda():
    legenda.renderizar()


def pagina_visao_geral():
    dados = carregar_dados()
    visao_geral.renderizar(dados, verde, _cores_graficos())


def pagina_situacao_matricula():
    dados = carregar_dados()
    matriculas.renderizar(dados)


def criar_paginas():
    # Registra uma rota própria para cada seção do aplicativo.
    return {
        "Início": st.Page(
            pagina_inicio, title="Início", icon=":material/home:", default=True
        ),
        "Apresentação": st.Page(
            pagina_apresentacao, title="Apresentação", icon=":material/chat_bubble:",
            url_path="apresentacao",
        ),
        "Legenda": st.Page(
            pagina_legenda, title="Legenda", icon=":material/menu_book:",
            url_path="legenda",
        ),
        "Visão geral": st.Page(
            pagina_visao_geral, title="Visão geral", icon=":material/dashboard:",
            url_path="visao-geral",
        ),
        "Situação de Matrícula": st.Page(
            pagina_situacao_matricula, title="Situação de Matrícula",
            icon=":material/fact_check:", url_path="situacao-de-matricula",
        ),
    }



def main():
    # Inicializa o roteamento nativo e a navegação lateral personalizada.
    global PAGINAS

    st.set_page_config(
        page_title=config.SITE_CONFIG["title"],
        page_icon=config.SITE_CONFIG["icon"],
        layout="wide",
        initial_sidebar_state="auto",
    )
    PAGINAS = criar_paginas()
    renderizar_estilos()
    atual = st.navigation(list(PAGINAS.values()), position="hidden")

    # As demais seções só podem ser abertas depois do login nesta sessão.
    if atual.title != "Início" and not st.session_state.get("autenticado", False):
        st.switch_page(PAGINAS["Início"])

    renderizar_navegacao(atual)

    if atual.title == "Início":
        st.markdown(
            """
            <style>
            [data-testid="stHeader"],
            section[data-testid="stSidebar"],
            [data-testid="stSidebarCollapsedControl"],
            [data-testid="stExpandSidebarButton"] { display: none !important; }
            </style>
            """,
            unsafe_allow_html=True,
        )

    atual.run()


PAGINAS = {}
main()
