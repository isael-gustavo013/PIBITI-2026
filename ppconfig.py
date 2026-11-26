"""Configurações do painel e nomes das colunas da fonte de dados."""

import streamlit as st

# Identidade da aba do navegador e endereço da fonte configurado nos secrets.
APP_TITLE = "Pesquisa de Dados"
APP_ICON = "📊"
APP_LAYOUT = "wide"
DATA_URL = st.secrets.get("DATA_URL", "")
# Nomes exatos das colunas consumidas pelo tratamento de dados.
START_YEAR_COLUMN = "ano_letivo_ini"
CURRENT_YEAR_COLUMN = "Ano_Let_Atual"
PERIOD_STATUS_COLUMN = "DESC_SIT_MATRICULA_PERIODO"
SEX_COLUMN = "sexo"
STUDENT_ID_COLUMN = "Cod_Aluno"
ENROLLMENT_DATE_COLUMN = "dt_matricula"
EXIT_EVENT_COLUMN = "Ultimo_Evento_Matricula"
COMPLETION_DATE_COLUMN = "__Dt_Conclusao_Curso"
LAST_PERIOD_COLUMN = "Ultimo_Periodo_Letivo_Presente"
LAST_CLASS_DATE_COLUMN = "Ultima_Aula_Presente"

# Parâmetros gerais do Streamlit e cores compartilhadas pelas páginas.
SITE_CONFIG = {
    "title": APP_TITLE,
    "icon": APP_ICON,
    "layout": APP_LAYOUT,
}

THEME = {
    "primary": "#185F28",
    "secondary": "#D93025",
    "dark": "#185F28",
    "background": "#FFFFFF",
    "surface": "#F2F2F2",
    "text": "#000000",
    "muted": "#585C5D",
    "blue": "#1976A5",
    "yellow": "#FFC107",
    "orange": "#E87516",
}

DEFAULT_PAGE = {
    "title": APP_TITLE,
    "icon": APP_ICON,
    "layout": APP_LAYOUT,
}
