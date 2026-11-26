"""Página de apresentação que reúne a antiga capa e o contexto da pesquisa."""

import base64
from pathlib import Path

import streamlit as st

ASSETS = Path(__file__).resolve().parents[1] / "assets"
LOGO = base64.b64encode((ASSETS / "ifce_logo.png").read_bytes()).decode("ascii")
FOTO = base64.b64encode((ASSETS / "estudante_destaque.webp").read_bytes()).decode("ascii")


def _renderizar_hero():
    """Apresenta o projeto e sua imagem principal em um layout responsivo."""
    st.markdown(
        f"""
        <style>
        .presentation-hero {{
            display: grid;
            grid-template-columns: minmax(0, 1.05fr) minmax(280px, .95fr);
            min-height: 370px;
            overflow: hidden;
            border-radius: 12px;
            background: #F2F2F2;
            margin: .25rem 0 2rem;
        }}
        .presentation-hero-copy {{
            align-self: center;
            padding: clamp(1.5rem, 4vw, 3.5rem);
        }}
        .presentation-logo {{
            display: block;
            width: auto;
            height: 104px;
            object-fit: contain;
            margin: 0 0 1.5rem;
        }}
        .presentation-eyebrow {{
            color: #185F28;
            font-size: .78rem;
            font-weight: 800;
            letter-spacing: .13em;
            text-transform: uppercase;
            margin: 0 0 .8rem;
        }}
        .presentation-hero h1 {{
            color: #111;
            font-size: clamp(2rem, 4vw, 3.35rem);
            line-height: 1.08;
            margin: 0 0 1rem;
        }}
        .presentation-hero-copy p {{
            color: #414746;
            font-size: 1.08rem;
            line-height: 1.65;
            margin: 0;
            max-width: 42rem;
        }}
        .presentation-hero-photo {{
            min-height: 370px;
            overflow: hidden;
        }}
        .presentation-hero-photo img {{
            display: block;
            width: 100%;
            height: 100%;
            min-height: 370px;
            object-fit: cover;
            object-position: 58% 0%;
        }}
        .presentation-lead {{
            color: #414746;
            font-size: 1.05rem;
            line-height: 1.7;
            max-width: 58rem;
            margin: 1.65rem 0 1.5rem;
        }}
        .presentation-menu-intro {{
            margin: 2.5rem 0 .8rem;
            padding-top: 1.5rem;
            border-top: 1px solid #DDE7DF;
        }}
        .presentation-menu-intro p {{
            color: #52685A;
            font-size: .96rem;
            line-height: 1.5;
            margin: .25rem 0 0;
        }}
        .research-cards {{
            display: grid;
            grid-template-columns: repeat(3, minmax(0, 1fr));
            gap: .85rem;
        }}
        .research-card {{
            min-height: 178px;
            box-sizing: border-box;
            padding: 1.2rem 1.25rem;
            border-radius: 12px;
            background: #185F28;
            color: #FFFFFF;
        }}
        .research-card h3 {{
            margin: 0 0 1rem;
            font-size: 1.15rem;
            line-height: 1.3;
            color: #FFFFFF;
        }}
        .research-card p {{
            margin: 0;
            color: #FFFFFF;
            line-height: 1.6;
        }}
        .research-note {{
            margin-top: 1rem;
            padding: .9rem 1rem;
            border: 1px solid #D4E4D6;
            border-radius: 10px;
            background: #ECF4ED;
            color: #244D2D;
            line-height: 1.5;
        }}
        .research-note p {{ margin: 0; }}
        .st-key-presentation-menu [data-testid="stHorizontalBlock"] {{
            gap: .7rem;
        }}
        .st-key-presentation-menu [data-testid="stPageLink"] a {{
            min-height: 62px;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: .8rem 1rem;
            border: 1px solid #185F28;
            border-radius: 9px;
            background: #185F28;
            color: #FFFFFF !important;
            font-size: .96rem;
            font-weight: 700;
            text-decoration: none;
            transition: background-color .15s ease, border-color .15s ease, transform .15s ease;
        }}
        .st-key-presentation-menu [data-testid="stPageLink"] a p {{
            color: inherit !important;
        }}
        .st-key-presentation-menu [data-testid="stPageLink"] a,
        .st-key-presentation-menu [data-testid="stPageLink"] a * {{
            color: #FFFFFF !important;
        }}
        .st-key-presentation-menu [data-testid="stPageLink"] a svg {{
            fill: currentColor !important;
        }}
        .st-key-presentation-menu [data-testid="stPageLink"] a:hover {{
            background: #227A34;
            border-color: #227A34;
            transform: translateY(-1px);
        }}
        .st-key-presentation-menu [data-testid="stPageLink"] a:focus-visible {{
            outline: 3px solid #FFC107;
            outline-offset: 2px;
        }}
        @media (max-width: 760px) {{
            .presentation-hero {{
                grid-template-columns: 1fr;
                min-height: 0;
            }}
            .presentation-hero-copy {{ padding: 1.5rem 1.35rem; }}
            .presentation-logo {{ height: 96px; }}
            .presentation-hero h1 {{ font-size: clamp(1.8rem, 8vw, 2.5rem); }}
            .research-cards {{ grid-template-columns: 1fr; gap: .7rem; }}
            .research-card {{ min-height: 0; }}
            .presentation-hero-photo {{ min-height: 230px; max-height: 38vh; }}
            .presentation-hero-photo img {{
                min-height: 230px;
                max-height: 38vh;
                object-position: 62% 18%;
            }}
            .presentation-menu-intro {{ margin-top: 2rem; padding-top: 1.25rem; }}
            .st-key-presentation-menu [data-testid="stHorizontalBlock"] {{
                flex-direction: column;
                gap: .55rem;
            }}
            .st-key-presentation-menu [data-testid="stColumn"] {{
                width: 100% !important;
                flex: 1 1 auto !important;
            }}
            .st-key-presentation-menu [data-testid="stPageLink"] a {{ min-height: 54px; }}
        }}
        </style>
        <section class="presentation-hero">
            <div class="presentation-hero-copy">
                <img class="presentation-logo" src="data:image/png;base64,{LOGO}"
                     alt="Instituto Federal do Ceará">
                <p class="presentation-eyebrow">Pesquisa PIBITI · PPGCC</p>
                <h1>Observatório de estudantes</h1>
                <p>Uma visão da trajetória acadêmica no Programa de Pós-Graduação em Ciência da Computação.</p>
            </div>
            <div class="presentation-hero-photo">
                <img src="data:image/webp;base64,{FOTO}"
                     alt="Estudante universitária estudando em uma biblioteca">
            </div>
        </section>
        """,
        unsafe_allow_html=True,
    )


def renderizar(paginas):
    """Reúne apresentação, critérios de leitura e atalhos às seções públicas."""
    _renderizar_hero()

    st.markdown(
        """
        <p class="presentation-lead">
            Este painel integra uma pesquisa PIBITI sobre a trajetória de estudantes
            da pós-graduação e a evasão no Programa de Pós-Graduação em Ciência da
            Computação (PPGCC). Os dados são apresentados de forma agregada para
            apoiar a leitura de matrículas, permanência, conclusão e saída.
        </p>
        """,
        unsafe_allow_html=True,
    )

    st.subheader("Sobre a pesquisa")
    st.markdown(
        """
        <section class="research-cards" aria-label="Informações sobre a pesquisa">
            <article class="research-card">
                <h3>Objetivo</h3>
                <p>Acompanhar indicadores da trajetória acadêmica e apoiar a compreensão
                da permanência e da saída de estudantes.</p>
            </article>
            <article class="research-card">
                <h3>Dados e recortes</h3>
                <p>Os gráficos anuais contam estudantes únicos por ano e permitem recortes
                por sexo e cor/raça, quando essa informação está disponível.</p>
            </article>
            <article class="research-card">
                <h3>Como interpretar</h3>
                <p>As contagens anuais mostram presença na trajetória registrada; não são
                uma taxa de evasão. A página de situação conta registros de matrícula.</p>
            </article>
        </section>
        <aside class="research-note">
            <p>As categorias refletem os status e as datas existentes na planilha de origem.
            Dados ausentes ou não reconhecidos aparecem como Outros ou Não informado.</p>
        </aside>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="presentation-menu-intro">
            <h2>Continue explorando</h2>
            <p>Escolha uma seção para consultar os dados ou entender os critérios usados.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    with st.container(key="presentation-menu"):
        atalhos = st.columns(3, gap="small")
        destinos = [
            ("Visão geral", ":material/dashboard:"),
            ("Situação de Matrícula", ":material/fact_check:"),
            ("Legenda", ":material/menu_book:"),
        ]
        for coluna, (destino, icone) in zip(atalhos, destinos):
            with coluna:
                st.page_link(
                    paginas[destino],
                    label=destino,
                    icon=icone,
                    width="stretch",
                )
