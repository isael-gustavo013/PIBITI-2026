"""Acesso de demonstração para testar seções privadas."""

import hmac

import streamlit as st

_USUARIO_TESTE = "loginteste"
_SENHA_TESTE = "senhateste"


def _mostrar_login():
    """Exibe um modal visual próprio, com formulário controlado pelo Streamlit."""
    st.markdown(
        """
        <style>
        .st-key-portal-divas-login-modal {
            position: fixed;
            inset: 0;
            width: 100vw;
            height: 100dvh;
            box-sizing: border-box;
            z-index: 9999;
            display: grid;
            place-items: center;
            padding: 1rem 1rem 1rem calc(var(--app-sidebar-width, 0px) + 1rem);
            background: linear-gradient(
                to right,
                transparent 0,
                transparent var(--app-sidebar-width, 0px),
                rgba(20, 24, 22, .48) var(--app-sidebar-width, 0px),
                rgba(20, 24, 22, .48) 100%
            );
            pointer-events: none;
        }
        .st-key-portal-divas-login-card {
            position: fixed;
            top: 50vh;
            left: calc((100vw + var(--app-sidebar-width, 0px)) / 2);
            transform: translate(-50%, -50%);
            width: min(100%, 30rem);
            box-sizing: border-box;
            padding: clamp(1.25rem, 4vw, 2rem);
            border: 1px solid rgba(81, 41, 103, .16);
            border-radius: 1.1rem;
            background: #fff;
            box-shadow: 0 1.5rem 5rem rgba(19, 15, 23, .24);
            pointer-events: auto;
        }
        .st-key-portal-divas-login-card h2 {
            margin: 0 0 .4rem;
            color: #291638;
            font-size: clamp(1.35rem, 4vw, 1.7rem);
        }
        .st-key-portal-divas-login-card h2 a {
            display: none !important;
        }
        .st-key-portal-divas-login-card [data-testid="stMarkdownContainer"] p {
            color: #51465A;
        }
        .st-key-portal-divas-login-card [data-testid="stForm"] {
            border: 0;
            padding: 0;
        }
        @media (max-width: 640px) {
            .st-key-portal-divas-login-modal {
                padding: .75rem .75rem .75rem calc(var(--app-sidebar-width, 0px) + .75rem);
            }
            .st-key-portal-divas-login-card { border-radius: .9rem; }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    with st.container(key="portal-divas-login-modal"):
        with st.container(key="portal-divas-login-card"):
            st.markdown("## Acesso ao Portal DIVAS")
            st.write("Esta seção é restrita. Entre com suas credenciais para continuar.")

            if st.session_state.pop("portal_divas_login_erro", False):
                st.error("Usuário ou senha incorretos.")

            with st.form("formulario-acesso-privado"):
                usuario = st.text_input("Usuário", autocomplete="username")
                senha = st.text_input(
                    "Senha", type="password", autocomplete="current-password"
                )
                entrar, fechar = st.columns(2)
                with entrar:
                    enviar = st.form_submit_button(
                        "Entrar", type="primary", use_container_width=True
                    )
                with fechar:
                    dispensar = st.form_submit_button(
                        "Fechar", use_container_width=True
                    )

            if dispensar:
                st.session_state["portal_divas_login_dispensado"] = True
                st.rerun()

            if not enviar:
                return

            usuario_valido = hmac.compare_digest(usuario, _USUARIO_TESTE)
            senha_valida = hmac.compare_digest(senha, _SENHA_TESTE)
            if usuario_valido and senha_valida:
                st.session_state["portal_divas_autenticado"] = True
                st.session_state.pop("portal_divas_login_dispensado", None)
                st.rerun()

            st.session_state["portal_divas_login_erro"] = True
            st.rerun()


def exigir_autenticacao():
    """Abre o pop-up ao entrar na seção, sem afetar a navegação pública."""
    if st.session_state.get("portal_divas_autenticado", False):
        return True

    # Após fechar o pop-up, uma nova execução (como ao trocar de rota)
    # não deve reabri-lo; ao voltar ao DIVAS, a rota limpa essa marca.
    if st.session_state.get("portal_divas_login_dispensado", False):
        return False

    _mostrar_login()
    return False


