"""Carregamento e preparação dos dados de matrícula para os gráficos."""

import re
import unicodedata
from datetime import datetime
from io import BytesIO

import pandas as pd
import requests
import streamlit as st
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

import ppconfig as config


# Normalização de status, datas e campos usados na leitura da planilha.
def normalizar(texto):
    texto = unicodedata.normalize("NFKD", str(texto))
    texto = "".join(c for c in texto if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", texto).strip().lower()


def extrair_ano(valor):
    resultado = re.search(r"\b(?:19|20)\d{2}\b", str(valor))
    return int(resultado.group()) if resultado else None


def converter_datas(coluna):
    texto = coluna.astype("string").str.extract(r"(\d{2}/\d{2}/\d{4})", expand=False)
    return pd.to_datetime(texto, format="%d/%m/%Y", errors="coerce")


def _tem_data_conclusao_valida(valor):
    if valor is None or pd.isna(valor):
        return False
    correspondencia = re.search(r"(\d{2}/\d{2}/\d{4})", str(valor))
    if not correspondencia:
        return False
    try:
        datetime.strptime(correspondencia.group(1), "%d/%m/%Y")
    except ValueError:
        return False
    return True


def classificar_situacao(status, data_conclusao=None):
    """Converte variações do arquivo em uma situação única do painel."""
    if _tem_data_conclusao_valida(data_conclusao):
        return "Formado"
    status = normalizar(status)
    if "concluiu" in status:
        return "Formado"
    if "concludente" in status:
        return "Concludente"
    if "cancel" in status:
        if "compuls" in status:
            return "Cancelamento compulsório"
        if "volunt" in status or status == "cancelou":
            return "Cancelamento voluntário"
        return "Cancelamento não especificado"
    if any(marcador in status for marcador in ("aband", "desist")):
        return "Abandono"
    if "tranc" in status:
        return "Trancado"
    if status.startswith((
        "aprovad", "matriculad", "matricula", "em aberto", "pediu vinculo institucional",
        "cursando", "em curso", "regular", "ativo",
    )):
        return "Matriculado"
    return "Outros"


def eh_saida(status, data_conclusao=None):
    return classificar_situacao(status, data_conclusao) in {
        "Abandono",
        "Cancelamento compulsório",
        "Cancelamento voluntário",
        "Cancelamento não especificado",
    }


def rotulo_sexo(valor):
    if pd.isna(valor):
        return "Não informado"
    valor = str(valor).strip().upper()
    return {"F": "Feminino", "M": "Masculino"}.get(valor, valor or "Não informado")


def localizar_coluna_cor_pele(colunas):
    """Localiza nomes comuns para o campo de cor/raça na planilha."""
    for coluna in colunas:
        nome = normalizar(coluna).replace("_", " ")
        if any(chave in nome for chave in ("desc cor", "cor da pele", "cor pele", "raca/cor", "raca cor", "cor raca", "raca", "etnia")):
            return coluna
    return None


def rotulo_cor_pele(valor):
    if pd.isna(valor) or not str(valor).strip():
        return "Não Informado"
    valor = str(valor).strip()
    if normalizar(valor) in {
        "nao dispoe da informacao",
        "nao quis declarar cor/raca",
    }:
        return "Não Informado"
    return valor


# Resumos por aluno único para tabelas e indicadores gerais.
def resumo_alunos(df):
    """Resume pessoas únicas pelo registro de matrícula com evento mais recente."""
    por_aluno = {}
    for indice, linha in df.iterrows():
        identificador = linha.get(config.STUDENT_ID_COLUMN)
        identificador = (
            str(identificador).strip()
            if pd.notna(identificador) and str(identificador).strip()
            else f"registro-{indice}"
        )
        evento = str(linha.get(config.EXIT_EVENT_COLUMN, ""))
        data_evento = pd.to_datetime(
            re.search(r"\d{2}/\d{2}/\d{4}", evento).group()
            if re.search(r"\d{2}/\d{2}/\d{4}", evento)
            else None,
            format="%d/%m/%Y",
            errors="coerce",
        )
        atual = por_aluno.get(identificador)
        if atual is None or (pd.notna(data_evento) and (pd.isna(atual[0]) or data_evento >= atual[0])):
            por_aluno[identificador] = (data_evento, linha)

    contagens = {
        "total": len(por_aluno),
        "sexo_total": {"Feminino": 0, "Masculino": 0},
        "ativos": {"Feminino": 0, "Masculino": 0},
        "com_exito": {"Feminino": 0, "Masculino": 0},
        "sem_exito": 0,
        "sem_exito_por_sexo": {"Feminino": 0, "Masculino": 0},
        "cancelamento_voluntario": 0,
        "cancelamento_voluntario_por_sexo": {"Feminino": 0, "Masculino": 0},
    }
    for _, linha in por_aluno.values():
        sexo = rotulo_sexo(linha.get(config.SEX_COLUMN))
        if sexo in contagens["sexo_total"]:
            contagens["sexo_total"][sexo] += 1
        situacao = classificar_situacao(
            linha.get(config.PERIOD_STATUS_COLUMN, ""),
            linha.get(config.COMPLETION_DATE_COLUMN),
        )
        if situacao == "Formado":
            if sexo in contagens["com_exito"]:
                contagens["com_exito"][sexo] += 1
        elif situacao in {
            "Abandono", "Cancelamento compulsório", "Cancelamento não especificado"
        }:
            contagens["sem_exito"] += 1
            if sexo in contagens["sem_exito_por_sexo"]:
                contagens["sem_exito_por_sexo"][sexo] += 1
        elif situacao == "Cancelamento voluntário":
            contagens["sem_exito"] += 1
            if sexo in contagens["sem_exito_por_sexo"]:
                contagens["sem_exito_por_sexo"][sexo] += 1
            contagens["cancelamento_voluntario"] += 1
            if sexo in contagens["cancelamento_voluntario_por_sexo"]:
                contagens["cancelamento_voluntario_por_sexo"][sexo] += 1
        elif situacao == "Matriculado" and sexo in contagens["ativos"]:
            contagens["ativos"][sexo] += 1
    return contagens


# Contagem por linha da planilha para a seção Situação de Matrícula.
def resumo_situacoes_matricula(df):
    """Conta cada registro de matrícula por situação e sexo."""
    contagens = {}
    for _, linha in df.iterrows():
        situacao_status = classificar_situacao(
            linha.get(config.PERIOD_STATUS_COLUMN, ""),
            linha.get(config.COMPLETION_DATE_COLUMN),
        )
        sexo = rotulo_sexo(linha.get(config.SEX_COLUMN))
        if situacao_status.startswith("Cancelamento"):
            situacao = "Cancelado"
        elif situacao_status == "Abandono":
            situacao = "Abandono"
        elif situacao_status == "Trancado":
            situacao = "Trancado"
        else:
            situacao = situacao_status
        chave = (situacao, sexo)
        contagens[chave] = contagens.get(chave, 0) + 1

    ordem = ["Cancelado", "Abandono", "Trancado", "Matriculado", "Concludente", "Formado", "Outros"]
    return pd.DataFrame([
        {
            "Situação": situacao,
            "Sexo": sexo,
            "Matrículas": quantidade,
            "Ordem": ordem.index(situacao),
        }
        for (situacao, sexo), quantidade in contagens.items()
    ], columns=["Situação", "Sexo", "Matrículas", "Ordem"])


def _ler_planilha_remota(data_url, usecols=None):
    """Baixa a planilha com timeout, tentativas limitadas e erros claros."""
    politica_retentativa = Retry(
        total=2,
        connect=2,
        read=2,
        status=2,
        backoff_factor=0.4,
        status_forcelist=(429, 500, 502, 503, 504),
        allowed_methods=frozenset({"GET"}),
        respect_retry_after_header=False,
    )
    adaptador = HTTPAdapter(max_retries=politica_retentativa)
    try:
        with requests.Session() as sessao:
            sessao.mount("https://", adaptador)
            sessao.mount("http://", adaptador)
            resposta = sessao.get(data_url, timeout=(5, 30))
            resposta.raise_for_status()
    except requests.RequestException as erro:
        raise RuntimeError(
            "Não foi possível acessar a planilha remota. Verifique a conexão, "
            "a URL configurada e a disponibilidade da fonte."
        ) from erro
    return pd.read_csv(
        BytesIO(resposta.content),
        sep=";",
        encoding="latin1",
        usecols=usecols,
    )


# Prepara os conjuntos de dados usados pelas páginas e pelos gráficos.
@st.cache_data(ttl=300, show_spinner=False)
def _carregar_dados(data_url):
    """Lê a planilha e retorna totais anuais e séries separadas por sexo."""
    if not data_url:
        raise ValueError("DATA_URL não foi configurada nos secrets do Streamlit.")
    df = _ler_planilha_remota(data_url)
    coluna_cor_pele = localizar_coluna_cor_pele(df.columns)
    resumo = resumo_alunos(df)
    colunas_necessarias = [
        config.START_YEAR_COLUMN,
        config.CURRENT_YEAR_COLUMN,
        config.PERIOD_STATUS_COLUMN,
        config.SEX_COLUMN,
        config.LAST_CLASS_DATE_COLUMN,
        config.COMPLETION_DATE_COLUMN,
    ]
    ausentes = [coluna for coluna in colunas_necessarias if coluna not in df.columns]
    if ausentes:
        raise ValueError(
            "A planilha não tem as colunas necessárias: "
            + ", ".join(ausentes)
            + ". Confira DATA_URL em ppconfig.py."
        )

    anos_inicio = df[config.START_YEAR_COLUMN].map(extrair_ano)
    anos_referencia = df[config.CURRENT_YEAR_COLUMN].map(extrair_ano)
    ano_final = anos_referencia.max()
    if pd.isna(ano_final):
        ano_final = anos_inicio.max()
    ano_final = int(ano_final)

    datas_ultima_aula = converter_datas(df[config.LAST_CLASS_DATE_COLUMN])
    datas_conclusao = converter_datas(df[config.COMPLETION_DATE_COLUMN])
    if config.EXIT_EVENT_COLUMN in df.columns:
        datas_evento = converter_datas(df[config.EXIT_EVENT_COLUMN])
    else:
        datas_evento = pd.Series(pd.NaT, index=df.index)

    anos_validos = [int(ano) for ano in anos_inicio.dropna()]
    if not anos_validos:
        raise ValueError("Não encontrei anos letivos iniciais válidos na planilha.")

    anos_grafico = list(range(min(anos_validos), ano_final + 1))
    registros = []
    for indice, linha in df.iterrows():
        ano_inicio = anos_inicio.loc[indice]
        if pd.isna(ano_inicio):
            if config.ENROLLMENT_DATE_COLUMN not in df.columns:
                continue
            ano_inicio = extrair_ano(linha[config.ENROLLMENT_DATE_COLUMN])
        if ano_inicio is None or pd.isna(ano_inicio):
            continue
        ano_inicio = int(ano_inicio)

        if eh_saida(
            linha[config.PERIOD_STATUS_COLUMN],
            linha.get(config.COMPLETION_DATE_COLUMN),
        ):
            data_saida = datas_ultima_aula.loc[indice]
            if pd.isna(data_saida):
                # Há registros sem última aula informada, mas com data do evento.
                data_saida = datas_evento.loc[indice]
            if pd.isna(data_saida):
                anos_ativos = []
            else:
                ano_saida = min(data_saida.year, ano_final)
                anos_ativos = list(range(ano_inicio, min(ano_saida, ano_final)))
                if ano_saida >= ano_inicio:
                    inicio_ano = pd.Timestamp(year=ano_saida, month=1, day=1)
                    fim_ano = pd.Timestamp(year=ano_saida, month=12, day=31)
                    ultima_atividade = min(data_saida.normalize(), fim_ano)
                    dias_ano = (fim_ano - inicio_ano).days + 1
                    dias_ativos = max(0, (ultima_atividade - inicio_ano).days + 1)
                    if dias_ativos / dias_ano * 100 > 60:
                        anos_ativos.append(ano_saida)
        else:
            conclusao = datas_conclusao.loc[indice]
            if pd.notna(conclusao) and conclusao.year <= ano_final:
                # O ano de conclusão não entra como ano ativo.
                ano_fim = min(max(ano_inicio, conclusao.year), ano_final)
                anos_ativos = list(range(ano_inicio, ano_fim))
            else:
                anos_ativos = list(range(ano_inicio, ano_final + 1))

        if config.STUDENT_ID_COLUMN in df.columns and pd.notna(linha[config.STUDENT_ID_COLUMN]):
            id_aluno = str(linha[config.STUDENT_ID_COLUMN]).strip()
        else:
            id_aluno = f"registro-{indice}"
        sexo = rotulo_sexo(linha[config.SEX_COLUMN])
        cor_pele = rotulo_cor_pele(linha[coluna_cor_pele]) if coluna_cor_pele else "Não informado"
        registros.extend(
            {"Cod_Aluno": id_aluno, "Ano": ano, "Sexo": sexo, "Cor_Pele": cor_pele}
            for ano in anos_ativos
            if ano in anos_grafico
        )

    alunos_ano = pd.DataFrame(registros, columns=["Cod_Aluno", "Ano", "Sexo", "Cor_Pele"])
    if alunos_ano.empty:
        contagem = pd.DataFrame(columns=["Ano", "Sexo", "Numero_Alunos"])
    else:
        alunos_ano = alunos_ano.drop_duplicates(subset=["Cod_Aluno", "Ano"])
        contagem = (
            alunos_ano.groupby(["Ano", "Sexo"])
            .size().rename("Numero_Alunos").reset_index()
        )

    sexos = sorted(
        {rotulo_sexo(valor) for valor in df[config.SEX_COLUMN].unique()},
        key=lambda sexo: {"Feminino": 0, "Masculino": 1}.get(sexo, 2),
    ) or ["Não informado"]
    serie = (
        contagem.pivot(index="Ano", columns="Sexo", values="Numero_Alunos")
        .reindex(index=anos_grafico, columns=sexos, fill_value=0)
        .fillna(0).astype(int)
    )
    serie.index.name = "Ano"
    por_sexo = serie.reset_index()
    contagem_cor_pele = (
        alunos_ano.drop_duplicates(subset=["Cod_Aluno", "Ano"])
        .groupby(["Ano", "Cor_Pele"]).size().rename("Numero_Alunos").reset_index()
        if not alunos_ano.empty
        else pd.DataFrame(columns=["Ano", "Cor_Pele", "Numero_Alunos"])
    )
    por_grupo = (
        alunos_ano.groupby(["Ano", "Sexo", "Cor_Pele"])
        .size().rename("Numero_Alunos").reset_index()
        if not alunos_ano.empty
        else pd.DataFrame(columns=["Ano", "Sexo", "Cor_Pele", "Numero_Alunos"])
    )
    cores_pele = sorted(contagem_cor_pele["Cor_Pele"].unique().tolist())
    serie_cor_pele = (
        contagem_cor_pele.pivot(index="Ano", columns="Cor_Pele", values="Numero_Alunos")
        .reindex(index=anos_grafico, columns=cores_pele, fill_value=0).fillna(0).astype(int)
    )
    serie_cor_pele.index.name = "Ano"
    totais = pd.DataFrame({"Ano": anos_grafico, "Estudantes ativos": serie.sum(axis=1).to_list()})
    return {
        "anos": anos_grafico,
        "sexos": sexos,
        "por_sexo": por_sexo,
        "por_cor_pele": serie_cor_pele.reset_index(),
        "por_grupo": por_grupo,
        "cores_pele": cores_pele,
        "totais": totais,
        "resumo_alunos": resumo,
        "situacoes_matricula": resumo_situacoes_matricula(df),
    }


def carregar_dados():
    """Retorna os dados preparados, atualizados no máximo a cada cinco minutos."""
    return _carregar_dados(config.DATA_URL)
