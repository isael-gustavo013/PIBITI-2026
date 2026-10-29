import streamlit as st

# Identidade e fonte dos dados do painel.
APP_TITLE = "Pesquisa de Dados"
APP_ICON = "📊"
APP_LAYOUT = "wide"
DATA_URL = st.secrets.get("DATA_URL", "")
# Credenciais temporárias para testar o fluxo de acesso na tela inicial.
TEST_LOGIN_USUARIO = "teste"
TEST_LOGIN_SENHA = "teste123"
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

# Opções aplicadas à página do Streamlit e aos componentes visuais.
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
