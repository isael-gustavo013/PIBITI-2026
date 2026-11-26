"""Testes das regras de classificação, download e preparação dos dados."""

import unittest
from unittest.mock import MagicMock, patch

import pandas as pd
import requests

import dados
import ppconfig as config


class ClassificacaoSituacaoTest(unittest.TestCase):
    """Confere a padronização de status e a consistência dos resumos."""

    def test_reconhece_variacoes_de_status(self):
        casos = {
            "Cancelou": "Cancelamento voluntário",
            "CANCELAMENTO COMPULSÓRIO": "Cancelamento compulsório",
            "Matrícula cancelada": "Cancelamento não especificado",
            "Desistência do curso": "Abandono",
            "Matrícula em andamento": "Matriculado",
            "Situação não mapeada": "Outros",
        }
        for status, esperado in casos.items():
            with self.subTest(status=status):
                self.assertEqual(dados.classificar_situacao(status), esperado)

    def test_status_e_data_de_conclusao_tem_a_mesma_classificacao(self):
        situacao = dados.classificar_situacao("Cancelou", "15/12/2024")
        self.assertEqual(situacao, "Formado")
        self.assertFalse(dados.eh_saida("Cancelou", "15/12/2024"))
        self.assertEqual(
            dados.classificar_situacao("Cancelou", "conclusão em 15/12/2024"),
            "Formado",
        )
        self.assertEqual(
            dados.classificar_situacao("Cancelou", "31/02/2024"),
            "Cancelamento voluntário",
        )

    def test_resumos_usam_a_mesma_classificacao(self):
        status = [
            "Cancelou",
            "Cancelou compulsório",
            "Matrícula cancelada",
            "Desistiu",
            "Matriculado",
            "Status não mapeado",
            "Concluiu o curso",
        ]
        df = pd.DataFrame(
            {
                config.STUDENT_ID_COLUMN: [f"aluno-{i}" for i in range(len(status))],
                config.SEX_COLUMN: ["F"] * len(status),
                config.PERIOD_STATUS_COLUMN: status,
                config.EXIT_EVENT_COLUMN: [None] * len(status),
                config.COMPLETION_DATE_COLUMN: [None] * len(status),
            }
        )

        alunos = dados.resumo_alunos(df)
        situacoes = dados.resumo_situacoes_matricula(df).set_index("Situação")

        self.assertEqual(alunos["ativos"]["Feminino"], 1)
        self.assertEqual(alunos["com_exito"]["Feminino"], 1)
        self.assertEqual(alunos["sem_exito"], 4)
        self.assertEqual(alunos["cancelamento_voluntario"], 1)
        self.assertEqual(situacoes.loc["Cancelado", "Matrículas"], 3)
        self.assertEqual(situacoes.loc["Abandono", "Matrículas"], 1)
        self.assertEqual(situacoes.loc["Matriculado", "Matrículas"], 1)
        self.assertEqual(situacoes.loc["Outros", "Matrículas"], 1)
        self.assertEqual(situacoes.loc["Formado", "Matrículas"], 1)


class DownloadPlanilhaTest(unittest.TestCase):
    """Verifica leitura remota, limites de coluna e mensagens de falha."""

    @patch("dados.requests.Session")
    def test_download_define_timeout_e_le_csv_com_separador(self, criar_sessao):
        sessao = criar_sessao.return_value.__enter__.return_value
        resposta = MagicMock()
        resposta.content = b"coluna_a;coluna_b\n1;dois\n"
        sessao.get.return_value = resposta

        planilha = dados._ler_planilha_remota("https://exemplo.invalid/dados.csv")

        sessao.get.assert_called_once_with(
            "https://exemplo.invalid/dados.csv", timeout=(5, 30)
        )
        politicas = [chamada.args[1].max_retries for chamada in sessao.mount.call_args_list]
        self.assertTrue(all(politica.total == 2 for politica in politicas))
        self.assertTrue(all(503 in politica.status_forcelist for politica in politicas))
        resposta.raise_for_status.assert_called_once_with()
        self.assertEqual(planilha.iloc[0].tolist(), [1, "dois"])

    @patch("dados.pd.read_csv")
    @patch("dados.requests.Session")
    def test_download_pode_limitar_colunas_lidas(
        self, criar_sessao, ler_csv
    ):
        sessao = criar_sessao.return_value.__enter__.return_value
        resposta = MagicMock()
        resposta.content = b"situacao;data;identificador\nFormado;01/01/2024;123\n"
        sessao.get.return_value = resposta
        colunas = [config.PERIOD_STATUS_COLUMN, config.COMPLETION_DATE_COLUMN]

        dados._ler_planilha_remota("https://exemplo.invalid/dados.csv", usecols=colunas)

        ler_csv.assert_called_once()
        self.assertEqual(ler_csv.call_args.kwargs["usecols"], colunas)

    @patch("dados.requests.Session")
    def test_erro_de_conexao_nao_expoe_a_url(self, criar_sessao):
        sessao = criar_sessao.return_value.__enter__.return_value
        sessao.get.side_effect = requests.Timeout(
            "https://exemplo.invalid/dados.csv?token=privado"
        )

        with self.assertRaisesRegex(RuntimeError, "planilha remota") as contexto:
            dados._ler_planilha_remota("https://exemplo.invalid/dados.csv?token=privado")

        self.assertNotIn("token=privado", str(contexto.exception))


class PipelineDadosTest(unittest.TestCase):
    """Valida as séries anuais e o reaproveitamento do cache de dados."""

    def test_prepara_series_anuais_e_usa_cache(self):
        df = pd.DataFrame(
            {
                config.STUDENT_ID_COLUMN: ["ativo", "abandono", "formado"],
                config.START_YEAR_COLUMN: ["2022", "2022", "2021"],
                config.CURRENT_YEAR_COLUMN: ["2024", "2024", "2024"],
                config.PERIOD_STATUS_COLUMN: [
                    "Matriculado", "Abandonou", "Concluiu o curso"
                ],
                config.SEX_COLUMN: ["F", "M", "F"],
                config.LAST_CLASS_DATE_COLUMN: [
                    "30/06/2024", "15/07/2023", "15/06/2023"
                ],
                config.COMPLETION_DATE_COLUMN: [None, None, "30/06/2023"],
                config.EXIT_EVENT_COLUMN: [None, None, None],
                "Desc_Cor_Pele": ["Parda", "Branca", "Amarela"],
            }
        )
        dados._carregar_dados.clear()
        try:
            with patch("dados._ler_planilha_remota", return_value=df) as baixar:
                primeiro = dados._carregar_dados("synthetic://planilha")
                segundo = dados._carregar_dados("synthetic://planilha")
                outra_fonte = dados._carregar_dados("synthetic://outra-planilha")

            self.assertEqual(
                [chamada.args[0] for chamada in baixar.call_args_list],
                ["synthetic://planilha", "synthetic://outra-planilha"],
            )
            self.assertEqual(primeiro["anos"], [2021, 2022, 2023, 2024])
            self.assertEqual(
                primeiro["totais"]["Estudantes ativos"].tolist(), [1, 3, 1, 1]
            )
            self.assertEqual(primeiro["por_sexo"].loc[1, "Feminino"], 2)
            self.assertEqual(primeiro["por_sexo"].loc[1, "Masculino"], 1)
            self.assertEqual(primeiro["cores_pele"], ["Amarela", "Branca", "Parda"])
            self.assertEqual(primeiro["resumo_alunos"]["sem_exito"], 1)
            self.assertEqual(segundo["totais"]["Estudantes ativos"].tolist(), [1, 3, 1, 1])
            self.assertEqual(outra_fonte["totais"]["Estudantes ativos"].tolist(), [1, 3, 1, 1])
        finally:
            dados._carregar_dados.clear()


if __name__ == "__main__":
    unittest.main()
