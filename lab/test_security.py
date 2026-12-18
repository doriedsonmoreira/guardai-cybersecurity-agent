"""
Suíte de testes defensivos (DevSecOps / Regressão de Segurança)
---------------------------------------------------------------
Valida em banco SQLite local em memória:
1. Que a versão vulnerável (lab/app_vulnerable.py) permitia bypass de login por concatenação SQL;
2. Que a versão corrigida (lab/app.py) autentica usuários legítimos e bloqueia entradas malformadas.

Como rodar na raiz do projeto:
    python3 -m unittest lab/test_security.py -v
"""

import unittest

from lab.app import autenticar_seguro, criar_banco_seguro
from lab.app_vulnerable import autenticar_vulneravel, criar_banco_laboratorio


class TestMitigacaoSQLInjection(unittest.TestCase):
    def setUp(self):
        self.conn_vuln = criar_banco_laboratorio()
        self.conn_segura = criar_banco_seguro()

    def tearDown(self):
        self.conn_vuln.close()
        self.conn_segura.close()

    def test_fluxo_legitimo_funciona_apos_correcao(self):
        """Credenciais corretas devem continuar autenticando normalmente."""
        resultado = autenticar_seguro(self.conn_segura, "estudante", "DioEstudo2026!")
        self.assertIsNotNone(resultado)
        self.assertEqual(resultado[1], "estudante")
        self.assertEqual(resultado[2], "student")

    def test_senha_incorreta_eh_recusada(self):
        """Senha incorreta não deve autenticar."""
        resultado = autenticar_seguro(self.conn_segura, "admin_lab", " senha_errada ")
        self.assertIsNone(resultado)

    def test_evidencia_falha_no_codigo_vulneravel_de_estudo(self):
        """Demonstra em ambiente controlado o defeito causado pela concatenação SQL."""
        entrada_teste = "admin_lab' --"
        resultado_vuln = autenticar_vulneravel(self.conn_vuln, entrada_teste, "qualquer")
        self.assertIsNotNone(resultado_vuln)

    def test_mitigacao_sqli_com_consulta_parametrizada(self):
        """Entradas com aspas e operadores SQL devem ser tratadas apenas como texto literal."""
        entradas_negativas = [
            ("admin_lab' --", "qualquer"),
            ("' OR '1'='1", "' OR '1'='1"),
            ("admin_lab'; DROP TABLE usuarios; --", "123"),
        ]
        for usuario_teste, senha_teste in entradas_negativas:
            with self.subTest(usuario=usuario_teste):
                resultado = autenticar_seguro(self.conn_segura, usuario_teste, senha_teste)
                self.assertIsNone(resultado)


if __name__ == "__main__":
    unittest.main()
