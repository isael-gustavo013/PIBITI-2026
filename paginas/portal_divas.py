"""Página inicial reservada para o Portal DIVAS."""

import streamlit as st


def renderizar():
    """Apresenta a seção Portal DIVAS sem antecipar conteúdo ainda não definido."""
    st.markdown(
        """
        <style>
        .stApp { background: #FFFFFF; }
        .stApp h1 { color: #291638; }
        .stApp h1::after {
            content: "";
            display: block;
            width: 3.5rem;
            height: .25rem;
            margin-top: .65rem;
            border-radius: 999px;
            background: #D41478;
        }
        .portal-divas-lead {
            margin: -.25rem 0 1.5rem;
            color: #51465A;
            font-size: 1.08rem;
            line-height: 1.6;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
    st.title("Portal DIVAS")
    st.markdown(
        '<p class="portal-divas-lead">Histórias, perfis e novidades de mulheres que inspiram, reunidos em um só lugar.</p>',
        unsafe_allow_html=True,
    )
