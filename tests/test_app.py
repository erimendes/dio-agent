import os
import sqlite3
import tempfile
import unittest

from agent.app import fazer_login, hash_senha, verificar_senha


class AppLoginTests(unittest.TestCase):
    def test_password_hash_is_salted_and_verifies_only_matching_password(self):
        senha = "senha-de-teste"

        hash_a = hash_senha(senha)
        hash_b = hash_senha(senha)

        self.assertNotEqual(hash_a, senha)
        self.assertNotEqual(hash_a, hash_b)
        self.assertTrue(verificar_senha(senha, hash_a))
        self.assertFalse(verificar_senha("senha-incorreta", hash_a))

    def test_login_verifies_stored_hash_and_rejects_sql_injection(self):
        diretorio_original = os.getcwd()
        with tempfile.TemporaryDirectory() as diretorio_temporario:
            try:
                os.chdir(diretorio_temporario)
                conexao = sqlite3.connect("banco_de_dados.db")
                conexao.execute(
                    "CREATE TABLE usuarios (username TEXT, password TEXT)"
                )
                conexao.execute(
                    "INSERT INTO usuarios VALUES (?, ?)",
                    ("ana", hash_senha("senha-correta")),
                )
                conexao.commit()
                conexao.close()

                self.assertEqual(
                    fazer_login("ana", "senha-correta"), "Acesso Permitido!"
                )
                self.assertEqual(
                    fazer_login("ana", "senha-incorreta"), "Acesso Negado."
                )
                self.assertEqual(
                    fazer_login("' OR '1'='1' -- ", "qualquer"),
                    "Acesso Negado.",
                )
            finally:
                os.chdir(diretorio_original)


if __name__ == "__main__":
    unittest.main()
