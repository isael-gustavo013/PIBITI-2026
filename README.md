# Observatório de estudantes do PPGCC

Painel Streamlit do projeto PIBITI-2026 sobre trajetórias acadêmicas e evasão na
pós-graduação, com indicadores agregados por sexo e, quando disponível, cor/raça.

## Requisitos

- Python 3.13
- Uma planilha CSV acessível pelo aplicativo, com separador `;` e codificação
  `latin1`.

## Instalação local

```bash
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Configure a URL da planilha no arquivo `.streamlit/secrets.toml`:

```toml
DATA_URL = "https://endereco-da-planilha.csv"
```

O arquivo de secrets é local e ignorado pelo Git. Não inclua credenciais ou
endereços privados no repositório. A fonte precisa conter as colunas descritas
em `ppconfig.py`; as datas esperadas usam o formato `dd/mm/aaaa`.

## Executar

```bash
streamlit run projeto.py
```

## Seções

- **Início:** entrada do painel.
- **Apresentação:** objetivo, recortes e orientações de leitura.
- **Legenda:** definições das categorias usadas nos indicadores.
- **Visão geral:** totais anuais e recortes por sexo e cor/raça.
- **Situação de Matrícula:** contagem de registros por situação.

O arquivo de dados é lido e processado novamente a cada cinco minutos. O
download tem timeout de conexão/leitura e tentativas automáticas limitadas para
falhas temporárias. A tela de acesso atual contém credenciais temporárias de
teste em `ppconfig.py`; ela não deve ser usada como autenticação de produção
antes de ser substituída por um mecanismo seguro.

## Verificações

Execute os testes da classificação, do pipeline e do download remoto com:

```bash
python -m unittest discover -s tests -v
```
