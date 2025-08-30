import unittest
from unittest.mock import patch
from app import Pessoa, PessoaRepository, PessoaService


class TestPessoa(unittest.TestCase):
    def test_str(self):
        pessoa = Pessoa("João", 30)
        self.assertEqual(str(pessoa), "Nome: João, Idade: 30")


class TestPessoaRepository(unittest.TestCase):
    def setUp(self):
        self.repo = PessoaRepository()
        self.pessoa = Pessoa("Maria", 25)

    def test_adicionar_e_listar(self):
        self.repo.adicionar(self.pessoa)
        self.assertIn(self.pessoa, self.repo.listar())

    def test_buscar_por_nome(self):
        self.repo.adicionar(self.pessoa)
        self.assertEqual(self.repo.buscar_por_nome("Maria"), self.pessoa)
        self.assertIsNone(self.repo.buscar_por_nome("Inexistente"))

    def test_atualizar(self):
        self.repo.adicionar(self.pessoa)
        atualizado = self.repo.atualizar("Maria", "Ana", 28)
        self.assertTrue(atualizado)
        pessoa_atualizada = self.repo.buscar_por_nome("Ana")
        self.assertIsNotNone(pessoa_atualizada)
        self.assertEqual(pessoa_atualizada.idade, 28)
        self.assertFalse(self.repo.atualizar("Inexistente", "Novo", 20))

    def test_remover(self):
        self.repo.adicionar(self.pessoa)
        removido = self.repo.remover("Maria")
        self.assertTrue(removido)
        self.assertIsNone(self.repo.buscar_por_nome("Maria"))
        self.assertFalse(self.repo.remover("Inexistente"))


class TestPessoaService(unittest.TestCase):
    def setUp(self):
        self.repo = PessoaRepository()
        self.service = PessoaService(self.repo)

    def test_criar_pessoa(self):
        self.service.criar_pessoa("Carlos", 40)
        self.assertIsNotNone(self.repo.buscar_por_nome("Carlos"))
        # Testa duplicidade usando patch para capturar print
        with patch("builtins.print") as mock_print:
            self.service.criar_pessoa("Carlos", 40)
            mock_print.assert_any_call("Pessoa já cadastrada.")

    def test_listar_pessoas(self):
        self.service.criar_pessoa("Lucas", 22)
        # Não testa print, apenas se adicionou
        pessoas = self.repo.listar()
        self.assertEqual(len(pessoas), 1)

    def test_atualizar_pessoa(self):
        self.service.criar_pessoa("Bia", 18)
        self.service.atualizar_pessoa("Bia", "Beatriz", 19)
        self.assertIsNotNone(self.repo.buscar_por_nome("Beatriz"))
        self.assertIsNone(self.repo.buscar_por_nome("Bia"))

    def test_remover_pessoa(self):
        self.service.criar_pessoa("Rafa", 35)
        self.service.remover_pessoa("Rafa")
        self.assertIsNone(self.repo.buscar_por_nome("Rafa"))


if __name__ == "__main__":
    unittest.main()
