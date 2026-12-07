
from django.test import TestCase
from doacoes.models import Doacao


class TestesDoacao(TestCase):

    def test_cadastrar_doacao(self):
        doacao = Doacao.objects.create(
            nome_doador='João Silva',
            tipo='alimento',
            descricao='Doação de alimentos.',
            quantidade=20,
            data_doacao='2026-12-05'
        )

        self.assertEqual(Doacao.objects.count(), 1)
        self.assertEqual(doacao.nome_doador, 'João Silva')

    def test_tipo_de_doacao(self):
        doacao = Doacao.objects.create(
            nome_doador='Maria Santos',
            tipo='roupa',
            descricao='Doação de roupas.',
            quantidade=10,
            data_doacao='2026-12-05'
        )

        self.assertEqual(doacao.get_tipo_display(), 'Roupa')

    def test_representacao_da_doacao(self):
        doacao = Doacao.objects.create(
            nome_doador='Carlos Souza',
            tipo='material',
            descricao='Material escolar.',
            quantidade=15,
            data_doacao='2026-12-05'
        )

        self.assertEqual(
            str(doacao),
            'Carlos Souza - Material'
        )

    def test_listagem_por_data_mais_recente(self):
        Doacao.objects.create(
            nome_doador='João',
            tipo='alimento',
            descricao='Primeira doação.',
            quantidade=5,
            data_doacao='2026-12-01'
        )

        Doacao.objects.create(
            nome_doador='Maria',
            tipo='roupa',
            descricao='Segunda doação.',
            quantidade=10,
            data_doacao='2026-12-05'
        )

        doacoes = Doacao.objects.all()

        self.assertEqual(
            doacoes.first().data_doacao.isoformat(),
            '2026-12-05'
        )
