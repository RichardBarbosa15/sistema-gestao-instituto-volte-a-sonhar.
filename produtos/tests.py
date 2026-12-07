
from django.test import TestCase
from produtos.models import Produto


class TestesProduto(TestCase):

    def test_cadastrar_produto(self):
        produto = Produto.objects.create(
            nome='Cesta básica',
            categoria='alimento',
            descricao='Produto para doação.',
            quantidade_estoque=10
        )

        self.assertEqual(Produto.objects.count(), 1)
        self.assertEqual(produto.nome, 'Cesta básica')

    def test_quantidade_inicial_padrao(self):
        produto = Produto.objects.create(
            nome='Material escolar',
            categoria='material'
        )

        self.assertEqual(produto.quantidade_estoque, 0)

    def test_representacao_do_produto(self):
        produto = Produto.objects.create(
            nome='Kit de higiene',
            categoria='higiene'
        )

        self.assertEqual(str(produto), 'Kit de higiene')

    def test_listagem_em_ordem_alfabetica(self):
        Produto.objects.create(
            nome='Sabonete',
            categoria='higiene'
        )

        Produto.objects.create(
            nome='Arroz',
            categoria='alimento'
        )

        produtos = Produto.objects.all()

        self.assertEqual(
            list(produtos.values_list('nome', flat=True)),
            ['Arroz', 'Sabonete']
        )
