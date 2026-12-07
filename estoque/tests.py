from django.test import TestCase
from django.core.exceptions import ValidationError

from produtos.models import Produto
from estoque.models import MovimentacaoEstoque


class TestesMovimentacaoEstoque(TestCase):

    def setUp(self):
        self.produto = Produto.objects.create(
            nome='Produto de teste',
            categoria='material',
            quantidade_estoque=10
        )

    def test_entrada_aumenta_estoque(self):
        MovimentacaoEstoque.objects.create(
            produto=self.produto,
            tipo='entrada',
            quantidade=5,
            responsavel='Teste'
        )

        self.produto.refresh_from_db()

        self.assertEqual(self.produto.quantidade_estoque, 15)

    def test_saida_diminui_estoque(self):
        MovimentacaoEstoque.objects.create(
            produto=self.produto,
            tipo='saida',
            quantidade=3,
            responsavel='Teste'
        )

        self.produto.refresh_from_db()

        self.assertEqual(self.produto.quantidade_estoque, 7)

    def test_impede_saida_maior_que_estoque(self):
        with self.assertRaises(ValidationError):
            MovimentacaoEstoque.objects.create(
                produto=self.produto,
                tipo='saida',
                quantidade=20,
                responsavel='Teste'
            )

        self.produto.refresh_from_db()

        self.assertEqual(self.produto.quantidade_estoque, 10)
        self.assertEqual(MovimentacaoEstoque.objects.count(), 0)

    def test_impede_quantidade_zero(self):
        with self.assertRaises(ValidationError):
            MovimentacaoEstoque.objects.create(
                produto=self.produto,
                tipo='entrada',
                quantidade=0,
                responsavel='Teste'
            )

        self.produto.refresh_from_db()

        self.assertEqual(self.produto.quantidade_estoque, 10)
        self.assertEqual(MovimentacaoEstoque.objects.count(), 0)

    def test_registra_movimentacao_no_historico(self):
        MovimentacaoEstoque.objects.create(
            produto=self.produto,
            tipo='entrada',
            quantidade=5,
            responsavel='Teste'
        )

        self.assertEqual(MovimentacaoEstoque.objects.count(), 1)