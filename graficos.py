"""Construtores dos gráficos do painel."""

import altair as alt
import pandas as pd


# Mantém fontes, rótulos e legendas consistentes entre os gráficos Altair.
def configurar_fonte(chart):
    fonte = "Segoe UI"
    return (
        chart.configure(font=fonte)
        .configure_axis(
            labelFont=fonte, titleFont=fonte,
            labelColor="#585C5D", titleColor="#000000",
        )
        .configure_legend(
            labelFont=fonte, titleFont=fonte,
            labelColor="#000000", titleColor="#000000",
        )
        .configure_title(font=fonte)
    )


def dados_por_sexo(dados):
    """Transforma a tabela anual larga em linhas adequadas ao Altair."""
    return dados["por_sexo"].melt(
        id_vars="Ano", var_name="Sexo", value_name="Numero_Alunos"
    )


# Série única usada para mostrar a evolução anual do total de estudantes ativos.
def grafico_totais(dados, cor):
    chart = (
        alt.Chart(dados["totais"])
        .mark_line(point=True, strokeWidth=3, color=cor)
        .encode(
            x=alt.X("Ano:Q", title="Ano", axis=alt.Axis(values=dados["anos"], labelAngle=-45, format="d")),
            y=alt.Y("Estudantes ativos:Q", title="Número de estudantes", scale=alt.Scale(domainMin=0)),
            tooltip=[alt.Tooltip("Ano:Q", title="Ano", format=".0f"), alt.Tooltip("Estudantes ativos:Q", format=",.0f")],
        )
        .properties(height=420)
    )
    return configurar_fonte(chart)


def grafico_visao_geral(
    dados, cor, cores, separar_por, sexos, cores_pele, tipo, indicador
):
    """Aplica filtros e monta a visão anual como total, grupos ou categorias."""
    base = dados["series_anuais"]
    base = base.loc[base["Indicador"] == indicador]
    filtrado = base.loc[
        base["Sexo"].isin(sexos) & base["Cor_Pele"].isin(cores_pele)
    ]
    anos = dados["anos"]
    campo = {"Sexo": "Sexo", "Cor/raça": "Cor_Pele"}.get(separar_por)

    if campo:
        grupos = sexos if campo == "Sexo" else cores_pele
        grupos = [grupo for grupo in grupos if grupo in filtrado[campo].unique()]
        indice_completo = pd.MultiIndex.from_product(
            [anos, grupos], names=["Ano", campo]
        )
        resumo = (
            filtrado.groupby(["Ano", campo])["Numero_Alunos"].sum()
            .reindex(indice_completo, fill_value=0)
            .rename("Numero_Alunos").reset_index()
        )
    else:
        resumo = (
            filtrado.groupby("Ano")["Numero_Alunos"].sum()
            .reindex(anos, fill_value=0)
            .rename("Numero_Alunos").rename_axis("Ano").reset_index()
        )
        grupos = []

    if campo == "Sexo":
        escala_cores = [cores.get(grupo, "#718096") for grupo in grupos]
    elif campo == "Cor_Pele":
        cores_fixadas = {
            "Amarela": "#9A6700",
            "Branca": "#4F6D7A",
            "Parda": "#B87333",
            "Preta": "#242424",
            "Não Informado": "#64748B",
        }
        paleta = ["#1976A5", "#185F28", "#E87516", "#8E44AD", "#C0392B", "#63776b"]
        escala_cores = [
            cores_fixadas.get(grupo, paleta[i % len(paleta)])
            for i, grupo in enumerate(grupos)
        ]
    else:
        escala_cores = []

    eixo_x = alt.X(
        "Ano:O", title="Ano", sort=anos,
        axis=alt.Axis(values=anos, labelAngle=-45),
    )
    tooltip = [
        alt.Tooltip("Ano:O", title="Ano"),
        *([alt.Tooltip(f"{campo}:N", title=separar_por)] if campo else []),
        alt.Tooltip("Numero_Alunos:Q", title=indicador, format=",.0f"),
    ]
    chart = alt.Chart(resumo)
    titulo_eixo = {
        "Estudantes ativos": "Estudantes ativos",
        "Ingressantes": "Ingressantes",
        "Formados": "Estudantes formados",
        "Saídas registradas": "Saídas registradas",
    }.get(indicador, indicador)

    if tipo == "Linha":
        encodings = {
            "x": eixo_x,
            "y": alt.Y(
                "Numero_Alunos:Q", title=titulo_eixo,
                scale=alt.Scale(domainMin=0),
            ),
            "tooltip": tooltip,
        }
        if campo:
            encodings["color"] = alt.Color(
                f"{campo}:N", title=separar_por, sort=grupos,
                scale=alt.Scale(domain=grupos, range=escala_cores),
            )
            chart = chart.mark_line(point=True, strokeWidth=3).encode(**encodings)
        else:
            chart = chart.mark_line(point=True, strokeWidth=3, color=cor).encode(**encodings)
    else:
        empilhado = tipo == "Colunas empilhadas"
        encodings = {
            "x": eixo_x,
            "y": alt.Y(
                "Numero_Alunos:Q", title=titulo_eixo,
                scale=alt.Scale(domainMin=0), stack="zero" if empilhado else None,
            ),
            "tooltip": tooltip,
        }
        if campo:
            encodings["color"] = alt.Color(
                f"{campo}:N", title=separar_por, sort=grupos,
                scale=alt.Scale(domain=grupos, range=escala_cores),
            )
            if not empilhado:
                encodings["xOffset"] = alt.XOffset(f"{campo}:N", sort=grupos)
        if campo:
            chart = chart.mark_bar().encode(**encodings)
        else:
            chart = chart.mark_bar(color=cor).encode(**encodings)

    return configurar_fonte(chart.properties(height=420))


# Compara a série anual de mulheres e homens em linhas ou colunas agrupadas.
def grafico_sexo(dados, cores, tipo="linha"):
    """Cria o gráfico anual por sexo com cores e marcas conforme o tipo pedido."""
    resumo = dados_por_sexo(dados)
    sexos = dados["sexos"]
    cores_selecionadas = [cores.get(sexo, "#718096") for sexo in sexos]
    maximo = max(int(resumo["Numero_Alunos"].max()), 0)
    ticks_y = list(range(0, maximo + 11, 10)) or [0, 10]
    eixos = {
        "y": alt.Y(
            "Numero_Alunos:Q", title="Número de estudantes",
            scale=alt.Scale(domainMin=0), axis=alt.Axis(values=ticks_y, grid=True),
        ),
        "color": alt.Color(
            "Sexo:N", title="Sexo", sort=sexos,
            scale=alt.Scale(domain=sexos, range=cores_selecionadas),
        ),
        "tooltip": [
            alt.Tooltip("Ano:Q", title="Ano", format=".0f"),
            alt.Tooltip("Sexo:N", title="Sexo"),
            alt.Tooltip("Numero_Alunos:Q", title="Estudantes", format=",.0f"),
        ],
    }
    chart = alt.Chart(resumo)
    if tipo == "linha":
        chart = chart.mark_line(point=True, strokeWidth=3).encode(
            x=alt.X("Ano:Q", title="Ano", axis=alt.Axis(values=dados["anos"], labelAngle=-45, format="d")),
            y=eixos["y"], color=eixos["color"], tooltip=eixos["tooltip"],
        )
    else:
        chart = chart.mark_bar().encode(
            x=alt.X("Ano:O", title="Ano", sort=dados["anos"], axis=alt.Axis(labelAngle=-45)),
            xOffset=alt.XOffset("Sexo:N", sort=sexos),
            y=eixos["y"], color=eixos["color"],
            tooltip=[
                alt.Tooltip("Ano:O", title="Ano"),
                alt.Tooltip("Sexo:N", title="Sexo"),
                alt.Tooltip("Numero_Alunos:Q", title="Estudantes", format=",.0f"),
            ],
        )
    return configurar_fonte(chart.properties(height=480))


def grafico_cor_pele(dados, tipo="barras"):
    """Compara as contagens anuais por categoria informada de cor/raça."""
    grupos = dados["cores_pele"] or ["Não informado"]
    resumo = dados["por_cor_pele"].melt(
        id_vars="Ano", var_name="Cor_Pele", value_name="Numero_Alunos"
    )
    paleta_por_grupo = {
        "Amarela": "#E5B923",
        "Branca": "#D9D9D9",
        "Parda": "#B87333",
        "Preta": "#242424",
        "Não Informado": "#64748B",
    }
    paleta = ["#1976A5", "#185F28", "#E87516", "#8E44AD", "#C0392B", "#63776b"]
    escala = alt.Scale(
        domain=grupos,
        range=[paleta_por_grupo.get(grupo, paleta[i % len(paleta)]) for i, grupo in enumerate(grupos)],
    )
    chart = alt.Chart(resumo)
    if tipo == "linha":
        chart = chart.mark_line(point=True, strokeWidth=3).encode(
            x=alt.X("Ano:Q", title="Ano", axis=alt.Axis(values=dados["anos"], labelAngle=-45, format="d")),
            y=alt.Y("Numero_Alunos:Q", title="Número de estudantes", scale=alt.Scale(domainMin=0)),
            color=alt.Color("Cor_Pele:N", title="Cor de Pele", sort=grupos, scale=escala),
        )
    else:
        chart = chart.mark_bar().encode(
            x=alt.X("Ano:O", title="Ano", sort=dados["anos"], axis=alt.Axis(labelAngle=-45)),
            y=alt.Y(
                "Numero_Alunos:Q", title="Número de estudantes",
                scale=alt.Scale(domainMin=0), stack="zero",
            ),
            color=alt.Color("Cor_Pele:N", title="Cor de Pele", sort=grupos, scale=escala),
        )
    chart = chart.encode(tooltip=[
        alt.Tooltip("Ano:Q", title="Ano", format=".0f"),
        alt.Tooltip("Cor_Pele:N", title="Cor de Pele"),
        alt.Tooltip("Numero_Alunos:Q", title="Estudantes", format=",.0f"),
    ])
    return configurar_fonte(chart.properties(height=480))


# Compara indicadores agregados de atividade, conclusão e saída por grupo.
def grafico_resumo_alunos(dados, cores):
    resumo = dados["resumo_alunos"]
    indicadores = pd.DataFrame(
        [
            ("Ativos · feminino", resumo["ativos"]["Feminino"], "Feminino"),
            ("Ativos · masculino", resumo["ativos"]["Masculino"], "Masculino"),
            ("Com êxito · feminino", resumo["com_exito"]["Feminino"], "Feminino"),
            ("Com êxito · masculino", resumo["com_exito"]["Masculino"], "Masculino"),
            ("Sem êxito", resumo["sem_exito"], "Sem êxito"),
        ],
        columns=["Indicador", "Quantidade", "Grupo"],
    )
    grupos = ["Feminino", "Masculino", "Sem êxito"]
    cores_grupo = [
        cores.get("Feminino", "#1976A5"),
        cores.get("Masculino", "#185F28"),
        "#E87516",
    ]
    chart = (
        alt.Chart(indicadores)
        .mark_bar(cornerRadiusEnd=4)
        .encode(
            x=alt.X("Quantidade:Q", title="Número de alunos", scale=alt.Scale(domainMin=0)),
            y=alt.Y(
                "Indicador:N",
                title=None,
                sort=[
                    "Ativos · masculino",
                    "Ativos · feminino",
                    "Com êxito · masculino",
                    "Com êxito · feminino",
                    "Sem êxito",
                ],
            ),
            color=alt.Color(
                "Grupo:N", title=None,
                scale=alt.Scale(domain=grupos, range=cores_grupo),
                legend=None,
            ),
            tooltip=[
                alt.Tooltip("Indicador:N", title="Indicador"),
                alt.Tooltip("Quantidade:Q", title="Alunos", format=",.0f"),
            ],
        )
        .properties(height=320)
    )
    return configurar_fonte(chart)
