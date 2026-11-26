"""Ponto de entrada e navegação do painel Streamlit."""

import base64
import importlib
from pathlib import Path

import streamlit as st

# Importa as dependências locais usadas na montagem das páginas.
import dados as modulo_dados
import graficos as modulo_graficos
import ppconfig as config
import autenticacao
from paginas import estudantes, inicio, legenda, matriculas, portal_divas, visao_geral

# Atualiza os módulos locais a cada execução do script pelo Streamlit.
config = importlib.reload(config)
autenticacao = importlib.reload(autenticacao)
modulo_dados = importlib.reload(modulo_dados)
modulo_graficos = importlib.reload(modulo_graficos)
estudantes = importlib.reload(estudantes)
inicio = importlib.reload(inicio)
legenda = importlib.reload(legenda)
portal_divas = importlib.reload(portal_divas)
visao_geral = importlib.reload(visao_geral)

_logo_mark_path = Path(__file__).resolve().parent / "assets" / "ifce_mark.png"
_logo_mark_white_path = Path(__file__).resolve().parent / "assets" / "ifce_mark_white.png"

# Expõe as cores de configuração usadas pelo CSS e pelas visualizações.
verde = config.THEME["primary"]
vermelho = config.THEME["secondary"]
azul = config.THEME["blue"]
amarelo = config.THEME["yellow"]
laranja = config.THEME["orange"]
verde_escuro = config.THEME.get("dark", verde)
fundo = config.THEME["background"]
superficie = config.THEME.get("surface", "#ffffff")


def navegar(destino):
    """Navega para uma página pelo nome exibido no menu inicial."""
    st.switch_page(PAGINAS[destino])


def renderizar_estilos(sidebar_expandida=False, tema_divas=False):
    """Aplica a identidade visual comum à navegação e às páginas do painel."""
    logo_branco = base64.b64encode(_logo_mark_white_path.read_bytes()).decode("ascii")
    cor_sidebar = "#512967" if tema_divas else verde_escuro
    cor_borda_sidebar = "#3C1E50" if tema_divas else "#124A1F"
    cor_sidebar_ativa = "#68427B" if tema_divas else "#247238"
    cor_acento_sidebar = "#D41478" if tema_divas else amarelo
    largura_sidebar = "17rem" if sidebar_expandida else "4.75rem"
    altura_botao_sidebar = "68px" if sidebar_expandida else "42px"
    altura_logo_sidebar = "64px" if sidebar_expandida else "54px"
    espacamento_itens_sidebar = "1rem" if sidebar_expandida else ".35rem"
    posicao_logo_sidebar = ".7rem" if sidebar_expandida else "center"
    recuo_logo_sidebar = "3.2rem" if sidebar_expandida else "0"
    largura_sidebar_mobile = (
        "min(17rem, 86vw)" if sidebar_expandida else "4.5rem"
    )
    estilos_sidebar_condensada = "" if sidebar_expandida else """
        [data-testid="stSidebar"] .sidebar-nav-label {
            height: 0; margin: 0; overflow: hidden; opacity: 0;
        }
        [data-testid="stSidebar"] button {
            justify-content: center !important; padding: 0 !important;
        }
        [data-testid="stSidebar"] button span[style*="display: contents"] {
            display: inline-block !important; position: absolute !important;
            width: 1px !important; height: 1px !important;
            padding: 0 !important; margin: -1px !important;
            overflow: hidden !important; clip: rect(0, 0, 0, 0) !important;
            clip-path: inset(50%) !important; white-space: nowrap !important;
            border: 0 !important;
        }
    """
    estilo_logo_recolhida = "" if sidebar_expandida else """
        [data-testid="stSidebar"] .st-key-sidebar-logo-home button p {
            display: none !important;
        }
    """
    st.markdown(
        f"""
        <style>
        .stApp, .stApp button, .stApp input, .stApp textarea, .stApp select,
        .stApp [data-testid="stMarkdownContainer"] {{ font-family: "Segoe UI", Arial, sans-serif; }}
        .stApp {{
            --app-sidebar-width: {largura_sidebar};
            background: {fundo}; color: {config.THEME['text']};
        }}
        [data-testid="stCaptionContainer"] {{ color: #585C5D !important; }}
        .vega-tooltip {{ color: #111827 !important; background: #fff !important;
            border: 1px solid #6b7280 !important; box-shadow: 0 2px 8px rgba(0,0,0,.2) !important; }}
        .vega-tooltip table, .vega-tooltip td, .vega-tooltip th {{ color: #111827 !important; }}
        [data-testid="stHeader"] {{ background: transparent; }}
        [data-testid="stSidebar"] {{
            width: {largura_sidebar} !important;
            min-width: {largura_sidebar} !important;
            flex: 0 0 {largura_sidebar} !important;
            transition: width .22s ease, min-width .22s ease, flex-basis .22s ease;
            z-index: 100;
        }}
        [data-testid="stSidebar"] > div {{
            background: {cor_sidebar};
            border-right: 1px solid {cor_borda_sidebar};
        }}
        [data-testid="stSidebarContent"] {{
            padding-left: .35rem !important;
            padding-right: .35rem !important;
            padding-top: .45rem !important;
        }}
        [data-testid="stSidebar"] img {{
            width: 2.75rem !important;
            height: 2.75rem !important;
            max-width: 2.75rem !important;
            object-fit: contain;
        }}
        [data-testid="stSidebarCollapseButton"],
        [data-testid="stSidebarCollapsedControl"],
        [data-testid="stExpandSidebarButton"] {{
            display: none !important;
        }}
        .sidebar-nav-label {{
            color: #D6E6D9; font-size: .68rem; font-weight: 750;
            letter-spacing: .13em; text-transform: uppercase;
            margin: 1rem .8rem .55rem;
            white-space: nowrap;
            transition: opacity .12s ease;
        }}
        {estilos_sidebar_condensada}
        [data-testid="stSidebar"] button {{
            display: flex; height: 48px; min-height: 48px; justify-content: flex-start;
            width: 100%; box-sizing: border-box;
            background: transparent !important; color: white !important;
            border: 1px solid transparent; border-left: 4px solid transparent;
            border-radius: 7px; box-shadow: none; padding: 0 .8rem;
            transition: background-color .15s ease, border-color .15s ease, color .15s ease;
        }}
        [data-testid="stSidebar"] button p,
        [data-testid="stSidebar"] button span {{
            color: white !important; font-weight: 600;
        }}
        [data-testid="stSidebar"] button span[data-testid="stIconMaterial"] {{
            flex: 0 0 auto;
            display: inline-flex;
            width: 1.5rem;
            height: 1.5rem;
            align-items: center;
            justify-content: center;
            font-size: 1.5rem !important;
            line-height: 1 !important;
            font-variation-settings: "FILL" 0, "wght" 500, "GRAD" 0, "opsz" 24 !important;
        }}
        [data-testid="stSidebar"] .st-key-sidebar-logo-home button {{
            min-height: 64px;
            background-image: url("data:image/png;base64,{logo_branco}") !important;
            background-repeat: no-repeat !important;
            background-position: {posicao_logo_sidebar} 42% !important;
            background-size: 2.25rem 2.25rem !important;
            padding-left: {recuo_logo_sidebar} !important;
        }}
        [data-testid="stSidebar"] .st-key-sidebar-logo-home button p {{
            margin: 0 !important;
            text-align: left !important;
            white-space: pre-line !important;
            font-family: "Arial Narrow", "Segoe UI", sans-serif !important;
            font-size: .68rem !important;
            font-weight: 800 !important;
            line-height: 1.15 !important;
            letter-spacing: .045em;
        }}
        [data-testid="stSidebar"] .st-key-sidebar-logo-home button p::first-line {{
            letter-spacing: .075em;
        }}
        [data-testid="stSidebar"] button:hover {{
            background: {cor_sidebar_ativa} !important; border-color: transparent !important;
            border-left-color: {cor_acento_sidebar} !important;
        }}
        [data-testid="stSidebar"] button[kind="primary"] {{
            background: {cor_sidebar_ativa} !important; color: white !important;
            border-color: transparent !important; border-left: 4px solid {cor_acento_sidebar} !important;
            font-weight: 750;
        }}
        [data-testid="stSidebar"] .st-key-sidebar-logo-home button,
        [data-testid="stSidebar"] .st-key-sidebar-logo-home button:hover,
        [data-testid="stSidebar"] .st-key-sidebar-logo-home button[kind="primary"] {{
            background-image: url("data:image/png;base64,{logo_branco}") !important;
            background-repeat: no-repeat !important;
            background-position: {posicao_logo_sidebar} 42% !important;
            background-size: 2.25rem 2.25rem !important;
            padding-left: {recuo_logo_sidebar} !important;
        }}
        [data-testid="stSidebar"] button:focus-visible {{
            outline: 3px solid {cor_acento_sidebar} !important; outline-offset: 2px !important;
            box-shadow: 0 0 0 1px {verde_escuro} !important;
        }}
        @media (max-width: 700px) {{
            .stApp {{ --app-sidebar-width: {largura_sidebar_mobile}; }}
            [data-testid="stSidebar"] {{
                width: {largura_sidebar_mobile} !important;
                min-width: {largura_sidebar_mobile} !important;
                flex-basis: {largura_sidebar_mobile} !important;
                transition: none;
            }}
            [data-testid="stSidebar"] > div {{ padding-top: .4rem; }}
        }}
        @media (prefers-reduced-motion: reduce) {{
            [data-testid="stSidebar"], [data-testid="stSidebar"] button {{ transition: none; }}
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
        [data-testid="stSidebar"] [data-testid="stVerticalBlock"] {{
            gap: {espacamento_itens_sidebar} !important;
        }}
        [data-testid="stSidebar"] div[data-testid="stButton"] > button {{
            height: {altura_botao_sidebar} !important;
            min-height: {altura_botao_sidebar} !important;
        }}
        [data-testid="stSidebar"] .st-key-sidebar-logo-home button {{
            height: {altura_logo_sidebar} !important;
            min-height: {altura_logo_sidebar} !important;
        }}
        {estilo_logo_recolhida}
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
    """Carrega os dados e mostra uma mensagem útil se a fonte falhar."""
    try:
        dados = modulo_dados.carregar_dados()
    except Exception as erro:
        st.error(f"Não foi possível carregar e preparar os dados: {erro}")
        st.stop()
    return dados


def renderizar_navegacao(atual):
    """Desenha o menu lateral e destaca a seção que está aberta."""
    expandida = st.session_state.get("sidebar_expandida", False)
    with st.sidebar:
        if st.button(
            "INSTITUTO FEDERAL  \nCeará",
            key="sidebar-logo-home",
            type="secondary",
            use_container_width=True,
        ):
            st.switch_page(PAGINAS["Apresentação"])

        if st.button(
            "Recolher menu" if expandida else "Expandir menu",
            key="alternar-sidebar",
            icon=(
                ":material/keyboard_double_arrow_left:"
                if expandida
                else ":material/keyboard_double_arrow_right:"
            ),
            use_container_width=True,
        ):
            st.session_state["sidebar_expandida"] = not expandida
            st.rerun()

        st.markdown(
            """
            <p class="sidebar-nav-label">Seções</p>
            """,
            unsafe_allow_html=True,
        )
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
    """Fornece as cores de séries usadas nos gráficos por sexo."""
    cores = {
        "Feminino": azul,
        "Masculino": verde,
        "Não informado": config.THEME.get("muted", "#63776b"),
    }
    return cores


def pagina_apresentacao():
    """Renderiza a página pública de entrada e apresentação do projeto."""
    inicio.renderizar(PAGINAS)


def pagina_legenda():
    """Abre as definições das situações e dos termos usados no painel."""
    legenda.renderizar()


def pagina_portal_divas():
    """Protege o acesso ao Portal DIVAS durante o teste do login."""
    if not autenticacao.exigir_autenticacao():
        return
    portal_divas.renderizar()


def pagina_visao_geral():
    """Carrega a fonte e apresenta o gráfico anual interativo."""
    dados = carregar_dados()
    visao_geral.renderizar(dados, verde, _cores_graficos())


def pagina_situacao_matricula():
    """Carrega a fonte e apresenta os totais por situação de matrícula."""
    dados = carregar_dados()
    matriculas.renderizar(dados)


def criar_paginas():
    # Mantém os nomes do menu associados às rotas nativas do Streamlit.
    return {
        "Apresentação": st.Page(
            pagina_apresentacao, title="Apresentação", icon=":material/chat_bubble:",
            url_path="apresentacao", default=True,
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
        "Portal DIVAS": st.Page(
            pagina_portal_divas, title="Portal DIVAS", icon=":material/diversity_3:",
            url_path="portal-divas",
        ),
    }



def main():
    """Configura a navegação pública e executa a página que foi selecionada."""
    global PAGINAS

    st.set_page_config(
        page_title=config.SITE_CONFIG["title"],
        page_icon=config.SITE_CONFIG["icon"],
        layout="wide",
        initial_sidebar_state="expanded",
    )
    PAGINAS = criar_paginas()
    atual = st.navigation(list(PAGINAS.values()), position="hidden")
    st.session_state.setdefault("sidebar_expandida", False)
    rota_anterior = st.session_state.get("rota_atual")
    if atual.title == "Portal DIVAS":
        if rota_anterior != "Portal DIVAS":
            # Uma nova entrada na seção apresenta o modal se não autenticou.
            st.session_state.pop("portal_divas_login_dispensado", None)
    elif (
        rota_anterior == "Portal DIVAS"
        and not st.session_state.get("portal_divas_autenticado", False)
    ):
        # A troca de rota encerra o modal até a próxima entrada no DIVAS.
        st.session_state["portal_divas_login_dispensado"] = True
    st.session_state["rota_atual"] = atual.title
    renderizar_estilos(
        sidebar_expandida=st.session_state["sidebar_expandida"],
        tema_divas=atual.title == "Portal DIVAS",
    )

    renderizar_navegacao(atual)

    atual.run()


PAGINAS = {}
main()
